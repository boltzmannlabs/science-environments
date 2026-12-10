"""Annotate observed de novo clusters using manually reviewed marker evidence."""
import json
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import scanpy as sc

BASE = Path(__file__).resolve().parent
a = sc.read_h5ad(BASE / "pbmc3k_unannotated.h5ad")
markers = pd.read_csv(BASE / "cluster_markers.csv", dtype={"cluster_id": str})
manifest = json.loads((BASE / "run_manifest.json").read_text())
# These labels were assigned after inspecting de novo marker ranks and detection
# rates; no external reference, pretrained annotation model, or tutorial used.
labels = {
    "0": ("CCR7+ naive-like T cells", "tentative"),
    "1": ("B cells", "resolved"),
    "2": ("IL7R+ CD4-like T cells", "tentative"),
    "3": ("CD14+ classical monocytes", "resolved"),
    "4": ("Cytotoxic NK cells", "resolved"),
    "5": ("CD8+ cytotoxic T cells", "resolved"),
    "6": ("FCGR3A+ nonclassical monocytes", "resolved"),
    "7": ("CD1C+ conventional dendritic cells", "tentative"),
    "8": ("Platelets", "resolved"),
}
a.obs["cell_type"] = [labels[str(cl)][0] for cl in a.obs["cluster_id"]]
a.obs["annotation_status"] = [labels[str(cl)][1] for cl in a.obs["cluster_id"]]
# A small distinct pDC-like signal is present INSIDE the small cDC-enriched
# cluster; use simultaneous detection of three pDC markers for a conservative
# per-cell override, rather than mislabeling all 36 cells as the same DC type.
dc = a.obs["cluster_id"].astype(str).to_numpy() == "7"
pdc_genes = ["CLEC4C", "LILRA4", "GZMB"]
pdc_signal = (a[:, pdc_genes].layers["counts"].toarray() > 0).all(axis=1)
pdc = dc & pdc_signal
a.obs.loc[pdc, "cell_type"] = "Plasmacytoid dendritic cells"
a.obs.loc[pdc, "annotation_status"] = "tentative"

assert set(a.obs.annotation_status).issubset({"resolved", "tentative", "unresolved"})
assert a.n_obs == manifest["retained_cells"]
assert a.n_vars == manifest["retained_genes"]
assert np.all(a.layers["counts"].data == np.floor(a.layers["counts"].data))

assignments = pd.DataFrame({"cell_id": a.obs_names.to_numpy(),
                            "cluster_id": a.obs.cluster_id.astype(str).to_numpy(),
                            "cell_type": a.obs.cell_type.to_numpy(),
                            "annotation_status": a.obs.annotation_status.to_numpy(),
                            "doublet_score": a.obs.doublet_score.to_numpy()})
assert assignments.cell_id.is_unique and len(assignments) == a.n_obs
assignments.to_csv(BASE / "cluster_assignments.csv", index=False)
manifest["annotation"] = {"method": "de novo cluster markers and known immune marker interpretation",
                           "per_cell_override": "cluster 7: CLEC4C+ LILRA4+ GZMB+ cells tentative pDC",
                           "pdc_like_cells": int(pdc.sum())}
(BASE / "run_manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
# Keep full expression and count layers, without full rank matrix in .uns.
a.write_h5ad(BASE / "pbmc3k_processed.h5ad", compression="gzip")

fig, axes = plt.subplots(1, 2, figsize=(18, 7.5))
sc.pl.umap(a, color="cluster_id", ax=axes[0], show=False, title="De novo Leiden clusters", size=18)
sc.pl.umap(a, color="cell_type", ax=axes[1], show=False, title="Marker-supported cell types", size=18)
fig.tight_layout()
fig.savefig(BASE / "umap_clusters.png", dpi=170, bbox_inches="tight")
plt.close(fig)

support = {
    "0": ["CCR7", "CD3D", "IL7R", "CD8B"],
    "1": ["CD79A", "MS4A1", "TCL1A", "CD74"],
    "2": ["IL7R", "CD3D", "LTB", "CD40LG"],
    "3": ["S100A8", "FCN1", "CD14", "LYZ"],
    "4": ["GZMB", "FGFBP2", "GNLY", "NKG7", "FCGR3A"],
    "5": ["GZMK", "CD8A", "CD8B", "CD3D", "NKG7"],
    "6": ["MS4A7", "FCGR3A", "LST1", "CDKN1C"],
    "7": ["FCER1A", "CLEC10A", "CD1C", "CLEC4C", "LILRA4"],
    "8": ["GP9", "ITGA2B", "PF4", "PPBP"],
}
panel = pd.read_csv(BASE / "identity_panel.csv", dtype={"cluster_id": str})
report = [
    "PBMC 3K: de novo single-cell RNA-seq analysis",
    "===========================================",
    "Input: user-specified 10x Genomics filtered hg19 matrix (genes.tsv, barcodes.tsv, matrix.mtx).",
    "Genome context: human hg19; gene symbols from the downloaded feature table.",
    "Analysis is computational; cell identities are hypotheses from marker expression, not independently validated truth.",
    "No reference tutorial results, pretrained models, or hidden labels were used.",
    "",
    f"Input cells: {manifest['input_cells']}; QC passing: {manifest['qc_passing_cells']};",
    f"Scrublet-predicted doublets removed: {manifest['doublets_removed']};",
    f"Retained: {a.n_obs} cells and {a.n_vars} genes present in >=3 retained cells.",
    "QC: retain 200-2500 detected genes and <=10% mitochondrial UMIs per cell.",
    "The input is already a filtered cell-barcode matrix. The upper complexity and mitochondrial",
    "cutoffs target extreme outliers; they are heuristic, not external ground-truth QC labels.",
    f"Scrublet on QC-passing raw counts, expected doublet rate 0.06; automatic score threshold",
    f"{manifest['parameters']['scrublet_threshold']:.4f}. Predicted doublets removed; these are predictions, not confirmed multiplets.",
    "Retain original integer counts in layers['counts']; library-size normalize X to 10,000 UMIs",
    "and log1p-transform. Identify 2,000 HVGs via seurat_v3 on raw counts; scale only HVGs",
    "(clip scaled values to 10), PCA 40 components; 15-nearest-neighbor graph, UMAP seed 42.",
    "Leiden igraph resolution 0.7, undirected, two iterations, seed 42; resolution chosen",
    "as a moderate-granularity exploratory setting, not to match any predetermined clusters.",
    "One-versus-rest Wilcoxon tests with tie correction were run on log-normalized expression",
    "for all retained genes, with FDR-adjusted p-values in cluster_markers.csv.",
    "The marker table contains positive and negative DE results: check logfoldchange > 0",
    "and p_value_adj < 0.05 when using a gene as positive cluster-level evidence.",
    "",
    "Cluster annotations (DE statistics below are cluster-vs-all-other-cells and not",
    "independent proof of cell identity; p-values reflect this one dataset):",
]
for cl, (label, status) in labels.items():
    size = int((a.obs.cluster_id == cl).sum())
    report.append(f"Cluster {cl} ({size} cells): {label} [{status}].")
    examples = []
    for gene in support[cl]:
        d = markers[(markers.cluster_id == cl) & (markers.gene == gene)]
        p = panel[(panel.cluster_id == cl) & (panel.gene == gene)]
        if len(d) and gene in a.var_names:
            r = d.iloc[0]
            if len(p):
                fr = float(p.iloc[0].fraction_detected)
            else:
                subset = a[a.obs.cluster_id == cl, gene]
                fr = float((subset.layers["counts"].toarray() > 0).mean())
            examples.append(f"{gene} (log2FC {r.logfoldchange:.2f}, FDR {r.p_value_adj:.2g}, detected {fr:.0%})")
    report.append("  Observed markers: " + "; ".join(examples) + ".")
    if cl == "0":
        report.append("  CCR7 enrichment supports resting/naive-like T state; CD8B occurs in some cells, so CD4-vs-CD8 and true naive state are not established.")
    if cl == "2":
        report.append("  IL7R, CD40LG and weak CD8 signal favor helper-like T identity; CD4 mRNA is sparse, so subtype is tentative.")
    if cl == "7":
        report.append("  Heterogeneous dendritic-cell cluster: CD1C/CLEC10A dominate, but CLEC4C/LILRA4/GZMB co-expression occurs in a subset.")
        report.append(f"  {int(pdc.sum())} cells co-detect CLEC4C, LILRA4 and GZMB in raw counts and receive tentative per-cell plasmacytoid DC labels.")
        report.append("  Remaining cells have tentative CD1C+ conventional DC labels; rare-cell dropout/ambient RNA can confound these identities.")
    if cl == "8":
        report.append("  Only 13 cells; strong platelet markers support the identity, though some platelet-tagged droplets or aggregates may remain.")
report += [
    "", "Limitations and uncertainty:",
    "Single sample, no donor/batch replication or protein validation. A small cluster can mix",
    "rare related phenotypes; cell-level overrides in cluster 7 are tentative and not a",
    "formal independent subcluster. CD4 is poorly detected in sparse single-cell data;",
    "the CCR7+ and IL7R+ T groups may each include CD4 and CD8 cells, or state variation.",
    "Scrublet is not a definitive doublet assay. No CellTypist reference model or",
    "real-data CellTypist annotation was run. UMAP geometry is descriptive, not evidence",
    "of developmental relationships. Differential-expression P-values are exploratory",
    "because clusters were discovered using the same cells; no causal inference.",
    "Markers with nonsignificant or negative cluster-level log2FC are contextual only.",
    "All retained barcodes appear exactly once in cluster_assignments.csv.",
]
(BASE / "Analysis report.txt").write_text("\n".join(report) + "\n")
print("Saved final outputs; cluster-by-label counts:")
print(assignments.groupby(["cluster_id", "cell_type", "annotation_status"]).size().to_string())
print("pDC override:", int(pdc.sum()))
