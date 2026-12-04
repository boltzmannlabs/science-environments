
"""De novo PBMC 3K analysis; no tutorial or reference labels used."""
import json
from pathlib import Path
import numpy as np
import pandas as pd
import scanpy as sc
import scrublet as scr
import anndata as ad
import importlib.metadata as metadata

SEED = 42
BASE = Path(__file__).resolve().parent
SOURCE = BASE.parent / "input/pbmc3k/filtered_gene_bc_matrices/hg19"
np.random.seed(SEED)
sc.settings.verbosity = 1

a = sc.read_10x_mtx(SOURCE, var_names="gene_symbols", make_unique=True)
a.var["mt"] = a.var_names.str.upper().str.startswith("MT-")
sc.pp.calculate_qc_metrics(a, qc_vars=["mt"], percent_top=None, inplace=True)
initial = a.n_obs
# The prefiltered 10x matrix starts at 212 detected genes. Retain broad
# gene complexity while excluding extreme high-complexity and MT outliers.
qc = (a.obs.n_genes_by_counts >= 200) & (a.obs.n_genes_by_counts <= 2500) & (a.obs.pct_counts_mt <= 10)
a = a[qc].copy()
qc_n = a.n_obs
print("QC passing", qc_n, "of", initial, "removed", initial-qc_n, flush=True)
# Detect multiplets on UNNORMALIZED integer counts before gene filtering.
model = scr.Scrublet(a.X.tocsc(), expected_doublet_rate=0.06, random_state=SEED)
scores, predicted = model.scrub_doublets(min_counts=2, min_cells=3, min_gene_variability_pctl=85,
                                          n_prin_comps=30, verbose=False)
a.obs["doublet_score"] = scores
print("Scrublet: threshold", model.threshold_, "predicted", int(predicted.sum()),
      "score quantiles", np.quantile(scores, [0, .5, .9, .95, .99, 1]).tolist(), flush=True)
a = a[~predicted].copy()
doublets = int(predicted.sum())
sc.pp.filter_genes(a, min_cells=3)
a.X = a.X.tocsr()
a.layers["counts"] = a.X.copy()
sc.pp.normalize_total(a, target_sum=1e4)
sc.pp.log1p(a)
sc.pp.highly_variable_genes(a, layer="counts", flavor="seurat_v3", n_top_genes=2000)
# Scale/PCA on HVGs only via separate working copy, preserve non-HVG genes in final X.
hvg = a[:, a.var.highly_variable].copy()
sc.pp.scale(hvg, max_value=10)
sc.tl.pca(hvg, n_comps=40, svd_solver="arpack", random_state=SEED)
a.obsm["X_pca"] = hvg.obsm["X_pca"].copy()
sc.pp.neighbors(a, n_neighbors=15, n_pcs=40, random_state=SEED)
sc.tl.umap(a, random_state=SEED)
sc.tl.leiden(a, resolution=0.7, flavor="igraph", n_iterations=2,
             directed=False, random_state=SEED, key_added="cluster_id")
sc.tl.rank_genes_groups(a, groupby="cluster_id", method="wilcoxon", use_raw=False,
                        n_genes=a.n_vars, pts=True, tie_correct=True)
markers = sc.get.rank_genes_groups_df(a, group=None)
markers = markers.rename(columns={"names": "gene", "scores": "score", "logfoldchanges": "logfoldchange",
                                  "pvals_adj": "p_value_adj", "pvals": "p_value"})
markers = markers.rename(columns={"group": "cluster_id"})
markers.to_csv(BASE / "cluster_markers.csv", index=False)
# Immune identity panel summarizes expression and cell detection per cluster;
# interpretation done only AFTER reviewing observed marker ranks.
panel = ["CD3D", "CD3E", "TRAC", "IL7R", "CCR7", "LTB", "CD4", "CD8A", "CD8B", "GZMK", "GZMB",
         "NKG7", "GNLY", "PRF1", "FCGR3A", "MS4A1", "CD79A", "CD79B", "CD74", "CD14", "LYZ", "S100A8",
         "S100A9", "FCN1", "LST1", "CST3", "FCER1A", "CLEC10A", "HLA-DRA", "LILRA4", "IRF7", "PPBP",
         "PF4", "MKI67", "HBB", "HBA1"]
rows = []
for cl in a.obs["cluster_id"].cat.categories:
    x = a[a.obs["cluster_id"] == cl]
    genes = [g for g in panel if g in x.var_names]
    mat = x[:, genes].X.toarray()
    rows.extend({"cluster_id": str(cl), "n_cells": x.n_obs, "gene": g,
                 "mean_log_expression": float(mat[:, j].mean()),
                 "fraction_detected": float((mat[:, j] > 0).mean())}
                for j, g in enumerate(genes))
pd.DataFrame(rows).to_csv(BASE / "identity_panel.csv", index=False)
manifest = {"input_cells": int(initial), "qc_passing_cells": int(qc_n),
            "doublets_removed": doublets, "retained_cells": int(a.n_obs), "retained_genes": int(a.n_vars),
            "seed": SEED,
            "parameters": {"qc_min_genes": 200, "qc_max_genes": 2500, "qc_max_pct_mt": 10,
                           "min_cells_per_gene": 3, "scrublet_expected_doublet_rate": 0.06,
                           "scrublet_threshold": None if model.threshold_ is None else float(model.threshold_),
                           "normalization_target_sum": 10000, "hvg_method": "seurat_v3",
                           "n_hvg": 2000, "n_pcs": 40, "n_neighbors": 15,
                           "leiden_resolution": 0.7, "marker_method": "wilcoxon"},
            "versions": {p: metadata.version(p) for p in
                         ("scanpy", "anndata", "scrublet", "numpy", "pandas", "scipy", "scikit-misc")}}
(BASE / "run_manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
# Retain intermediate until annotation mapping is derived from actual results.
a.uns.pop("rank_genes_groups")
a.write_h5ad(BASE / "pbmc3k_unannotated.h5ad", compression="gzip")
print("cluster sizes:", a.obs.cluster_id.value_counts().sort_index().to_dict(), flush=True)
for cl in a.obs.cluster_id.cat.categories:
    m = markers[markers.cluster_id == cl].head(20)
    print("cluster", cl, "top markers:", ", ".join(m.gene.astype(str)), flush=True)
print("manifest", json.dumps(manifest), flush=True)
