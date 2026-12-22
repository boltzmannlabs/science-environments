"""Verify that output artifacts match the downloaded input and each other."""
import json
from pathlib import Path
import anndata as ad
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import scanpy as sc

base = Path(__file__).resolve().parent
source = sc.read_10x_mtx(base.parent / "input/pbmc3k/filtered_gene_bc_matrices/hg19",
                         var_names="gene_symbols", make_unique=True)
a = ad.read_h5ad(base / "pbmc3k_processed.h5ad")
rows = pd.read_csv(base / "cluster_assignments.csv", dtype={"cell_id": str, "cluster_id": str})
m = json.loads((base / "run_manifest.json").read_text())
markers = pd.read_csv(base / "cluster_markers.csv")
assert len(source) == m["input_cells"] == 2700
assert m["qc_passing_cells"] - m["doublets_removed"] == len(rows) == a.n_obs == m["retained_cells"]
assert a.n_vars == m["retained_genes"]
assert rows.cell_id.is_unique and rows.cell_id.tolist() == a.obs_names.tolist()
assert set(rows.cell_id).issubset(set(source.obs_names))
assert rows.cluster_id.tolist() == a.obs.cluster_id.astype(str).tolist()
assert rows.cell_type.tolist() == a.obs.cell_type.tolist()
assert rows.annotation_status.tolist() == a.obs.annotation_status.tolist()
assert set(rows.annotation_status).issubset({"resolved", "tentative", "unresolved"})
assert a.var.highly_variable.dtype == bool and a.var.highly_variable.sum() == 2000
assert a.obsm["X_pca"].shape == (a.n_obs, 40)
assert a.obsm["X_umap"].shape == (a.n_obs, 2)
assert (a.layers["counts"] != source[a.obs_names, a.var_names].X).nnz == 0
assert np.all(a.layers["counts"].data == np.floor(a.layers["counts"].data))
assert np.isfinite(a.X.data).all() and (a.X.data >= 0).all()
assert np.allclose(np.asarray(np.expm1(a.X).sum(axis=1)).ravel(), 10000, rtol=2e-4)
assert {"cluster_id", "gene", "score", "logfoldchange", "p_value_adj"}.issubset(markers.columns)
assert set(markers.cluster_id.astype(str)) == set(rows.cluster_id)
assert plt.imread(base / "umap_clusters.png").size > 0
assert (base / "Analysis report.txt").stat().st_size > 0
print("VERIFIED: input barcodes and integer counts match; all required artifacts consistent")
print("Cells", a.n_obs, "genes", a.n_vars, "HVG", a.var.highly_variable.sum(),
      "clusters", rows.cluster_id.nunique(), "marker rows", len(markers))
