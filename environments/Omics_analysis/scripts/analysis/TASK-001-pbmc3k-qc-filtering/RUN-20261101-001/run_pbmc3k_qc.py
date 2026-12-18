"""Auditable PBMC3k raw-count QC; run in scrnaseq_celltype_annotation."""
from pathlib import Path
import hashlib
import json
import os
from importlib import metadata

import numpy as np
import pandas as pd
import scanpy as sc
import scrublet as scr

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / 'input/pbmc3k/filtered_gene_bc_matrices/hg19'
ARCHIVE = ROOT / 'input/pbmc3k/pbmc3k_filtered_gene_bc_matrices.tar.gz'
OUT = ROOT / 'pbmc3k_qc_filtering'
SOURCE_URL = 'https://cf.10xgenomics.com/samples/cell-exp/1.1.0/pbmc3k/pbmc3k_filtered_gene_bc_matrices.tar.gz'

# Analyze all matrix columns; no Scanpy pre-filtering or symbol rewriting of cell IDs.
barcodes = (SOURCE / 'barcodes.tsv').read_text().splitlines()
assert len(barcodes) == len(set(barcodes))
a = sc.read_10x_mtx(SOURCE, var_names='gene_ids', make_unique=True, cache=False)
assert a.n_obs == len(barcodes) and a.obs_names.tolist() == barcodes
assert a.X.min() >= 0 and np.all(a.X.data == np.floor(a.X.data))
a.var['mt'] = a.var['gene_symbols'].str.upper().str.startswith('MT-')
sc.pp.calculate_qc_metrics(a, qc_vars=['mt'], percent_top=None, inplace=True)
obs = a.obs
min_genes, max_genes, max_mt_pct = 200, 2500, 5.0
low = obs['n_genes_by_counts'].to_numpy() < min_genes
high = obs['n_genes_by_counts'].to_numpy() > max_genes
mt = obs['pct_counts_mt'].to_numpy() > max_mt_pct
pass_qc = ~(low | high | mt)

# Scrublet receives unnormalized UMI counts for QC-passing barcodes only.
qc = a[pass_qc].copy()
s = scr.Scrublet(qc.X, expected_doublet_rate=0.06, sim_doublet_ratio=2.0, random_state=42)
scores, doublet_calls = s.scrub_doublets(
    n_prin_comps=30, use_approx_neighbors=False, verbose=True
)
assert np.isfinite(scores).all() and len(scores) == qc.n_obs
assert s.threshold_ is not None and np.isfinite(s.threshold_)
doublet = np.zeros(a.n_obs, dtype=bool)
doublet[pass_qc] = doublet_calls
score_all = np.full(a.n_obs, np.nan)
score_all[pass_qc] = scores
retained = pass_qc & ~doublet

reasons = []
for l, h, m, d in zip(low, high, mt, doublet):
    why = []
    if l: why.append('n_genes_by_counts<200')
    if h: why.append('n_genes_by_counts>2500')
    if m: why.append('pct_counts_mt>5')
    if d: why.append('scrublet_predicted_doublet')
    reasons.append(';'.join(why))
cell_qc = pd.DataFrame({
    'cell_id': barcodes,
    'status': np.where(retained, 'retained', 'excluded'),
    'exclusion_reason': reasons,
    'total_counts': obs['total_counts'].to_numpy().astype(int),
    'n_genes_by_counts': obs['n_genes_by_counts'].to_numpy().astype(int),
    'pct_counts_mt': obs['pct_counts_mt'].to_numpy(),
    'scrublet_score': score_all,
    'scrublet_predicted_doublet': pd.array(np.where(pass_qc, doublet, pd.NA), dtype='boolean'),
})
assert cell_qc.cell_id.is_unique and cell_qc.cell_id.tolist() == barcodes
assert (cell_qc.exclusion_reason.eq('') == cell_qc.status.eq('retained')).all()
assert int((cell_qc.status == 'retained').sum()) == int(retained.sum())

# Gene detection from retained cells only. Preserve unmodified UMI counts.
kept = a[retained].copy()
sc.pp.filter_genes(kept, min_cells=3)
assert kept.n_obs == int(retained.sum())
assert kept.X.min() >= 0 and np.all(kept.X.data == np.floor(kept.X.data))
assert kept.obs_names.tolist() == cell_qc.loc[retained, 'cell_id'].tolist()
assert kept.n_vars == int(np.count_nonzero(np.asarray((a[retained].X > 0).sum(axis=0)).ravel() >= 3))
manifest = {
    'input_cells': int(a.n_obs),
    'qc_passing_cells': int(pass_qc.sum()),
    'doublets_removed': int(doublet.sum()),
    'retained_cells': int(retained.sum()),
    'retained_genes': int(kept.n_vars),
    'qc_excluded_cells': int((~pass_qc).sum()),
    'low_gene_cells': int(low.sum()),
    'high_gene_cells': int(high.sum()),
    'high_mito_cells': int(mt.sum()),
    'input_genes': int(a.n_vars),
    'input_matrix_nonzero_entries': int(a.X.nnz),
    'mitochondrial_genes': int(a.var.mt.sum()),
    'seed': 42,
    'parameters': {
        'min_detected_genes_inclusive': min_genes,
        'max_detected_genes_inclusive': max_genes,
        'max_mitochondrial_percent_inclusive': max_mt_pct,
        'retained_gene_min_cells_inclusive': 3,
        'scrublet_expected_doublet_rate': 0.06,
        'scrublet_sim_doublet_ratio': 2.0,
        'scrublet_n_prin_comps': 30,
        'scrublet_use_approx_neighbors': False,
        'scrublet_auto_threshold': float(s.threshold_),
        'scrublet_detected_doublet_rate': float(s.detected_doublet_rate_),
        'scrublet_detectable_doublet_fraction': float(s.detectable_doublet_fraction_),
    },
    'versions': {name: metadata.version(name) for name in
                 ['scanpy', 'anndata', 'numpy', 'pandas', 'scipy', 'scrublet', 'scikit-learn']},
    'source_url': SOURCE_URL,
    'source_archive_sha256': hashlib.sha256(ARCHIVE.read_bytes()).hexdigest(),
    'source_genome': 'hg19',
    'source_matrix_description': '10x filtered_gene_bc_matrices/hg19 (not unfiltered droplets)',
}
assert manifest['qc_passing_cells'] + manifest['qc_excluded_cells'] == manifest['input_cells']
assert manifest['qc_passing_cells'] - manifest['doublets_removed'] == manifest['retained_cells']

OUT.mkdir(parents=True, exist_ok=True)
cell_qc.to_csv(OUT / 'cell_qc.csv', index=False, na_rep='')
(OUT / 'run_manifest.json').write_text(json.dumps(manifest, indent=2) + '\n')
kept.write_h5ad(OUT / 'retained_raw_counts.h5ad', compression='gzip')

qs = obs[['n_genes_by_counts', 'total_counts', 'pct_counts_mt']].quantile([0, .01, .5, .95, .99, 1]).round(3)
report = f'''PBMC 3K: QC filtering and doublet assessment

Input: {SOURCE_URL}
Archive SHA-256 (local provenance, no publisher checksum comparison): {manifest['source_archive_sha256']}
The 10x-provided filtered hg19 matrix was inspected before QC: {a.n_obs} distinct barcodes,
{a.n_vars} genes, {a.X.nnz} nonzero entries, {int(a.X.sum())} integer UMI counts,
{int(a.var.mt.sum())} mitochondrial genes (gene symbols beginning MT-).
This is already a vendor-filtered barcode matrix, not unfiltered droplets.
The cell_id values exactly match the barcodes.tsv order; gene IDs are from genes.tsv.

QC metrics calculated on raw counts: detected genes, UMI counts, fraction of UMI counts
assigned to MT- genes. Percent mitochondrial is on a 0-100 scale.
Observed distributions (min / 1% / median / 95% / 99% / max):
{qs.to_string()}

Decision rules (applied together to all input cells, with every failed rule listed):
  detected genes < 200: {int(low.sum())} cells;
  detected genes > 2500: {int(high.sum())} cells;
  mitochondrial percentage > 5: {int(mt.sum())} cells.
The 200-gene floor screens severely low-complexity cells; all vendor-filtered
barcodes already exceed it (observed minimum {int(obs.n_genes_by_counts.min())}).
The upper 2500-gene cutoff flags the extreme high-complexity tail (99th
percentile {obs.n_genes_by_counts.quantile(.99):.2f}), a conservative potential-multiplet
flag; high-complexity real cells can also be excluded. The 5% MT cutoff is
above the observed 95th percentile ({obs.pct_counts_mt.quantile(.95):.3f}%) and screens
unusually mitochondria-rich, potentially stressed/damaged cells; this is not
a measured viability assay. No additional UMI cutoff is applied because
complexity and mt% suffice and the observed min UMI count is
{int(obs.total_counts.min())}; UMI counts are reported for auditing.

After joint QC: {int(pass_qc.sum())} pass and {int((~pass_qc).sum())} fail. Exactly
{int((low.astype(int) + high.astype(int) + mt.astype(int) > 1).sum())} barcodes failed more than one rule. Exclusion reasons in
cell_qc.csv list all joint failures, separated by semicolons. Doublet
scores for QC-failing cells are blank (not assessed).

Scrublet {metadata.version('scrublet')} was applied only to QC-passing raw
count vectors, with expected_doublet_rate=0.06 (an assumption, not measured
for this capture), sim_doublet_ratio=2.0, random_state=42,
n_prin_comps=30, use_approx_neighbors=False. Other scrub_doublets
preprocessing parameters are package defaults. Its automatically estimated
threshold was {s.threshold_:.6f}; observed predicted-doublet fraction
{s.detected_doublet_rate_:.4%}, simulated detectable fraction
{s.detectable_doublet_fraction_:.4%}. Score and call are recorded per assessed
cell. Scrublet's simulation/embedding uses internal transformations for
classification; no normalization or embedding is saved to the output.
{int(doublet.sum())} QC-passing predicted doublets were excluded. Scrublet
predictions are uncertain: homotypic doublets can be missed and some
heterotypic/rare singlets falsely called. No ground-truth labels are available.

Final: {int(retained.sum())} retained cells, {kept.n_vars} genes detected in >=3
retained cells; retained_raw_counts.h5ad holds only these cells and genes,
with unnormalized integer-valued UMI counts. No clustering, cell-type
annotation or biological accuracy validation was performed.

Environment versions: {json.dumps(manifest['versions'], sort_keys=True)}
Reproducible script: {Path(__file__).resolve()}
'''
(OUT / 'Analysis report.txt').write_text(report)
print(json.dumps(manifest, indent=2))
print('Outputs:', OUT.resolve())
