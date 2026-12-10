# glucocorticoid_response_bulk_rnaseq: scoring methods

One score from 0 to 1: the equal-weight mean of 7 items. A sensitivity range is given (each item doubled in turn). No pass/fail. Not averaged with other tasks. If two runs' ranges overlap, do not call the difference real.

## Items
Plausibility and consistency (`compare_gluco.py`, no paper needed)
1. internal_consistency: share of 22 checks passed (columns, direction vs sign, significant flag vs stated thresholds, summary.json counts vs CSVs, response_comparison vs DE tables, donor/cell-type design).
2. canonical_gc_genes: FKBP5, DUSP1, TSC22D3, PER1 (matched by Ensembl ID) up and significant in both cell types (8 of 8).
3. broad_patterns: 8 checks (monocyte response larger than macrophage; up exceeds down; both directions in each; shared genes same direction; most macrophage hits also in monocytes).

Paper reference (`compare_gluco_ref.py`, method- and threshold-free)
4. sign_agreement: sign match on genes significant in the paper (padj<0.05, |log2FC|>1, baseMean>20) and tested by the run.
5. lfc_correlation: Spearman correlation of log2FC over genes tested by both.
6. top100_overlap: overlap of top 100 genes by p-value rank (rank-based, so no threshold effect).
7. celltype_contrast: 1 - |run monocyte-vs-macrophage log2FC correlation - paper's|.
Items 4 to 6 are averaged over the two cell types.

## Reported, not scored
Number of significant genes, Jaccard overlap of significant sets, coverage, gene_symbol filling, report quality (reviewed separately).

## Reference
Wang et al. 2019 (PMC6391480), Supplementary Dataset 1: DESeq2 on the same MMSEQ values (LN(RPKM)). Orientation: positive log2FC = higher with TA (FKBP5 +4.2). Hidden from the agent. It is a noisy published analysis, not ground truth (4 donors).

## Baseline
`baseline_gluco.py`: plain paired t-test on the paper file's per-sample values. Only items 4 to 7 apply. Used to judge difficulty: sign agreement and correlation barely separate it from the agent; top-100 overlap does.

## Usage
python3 -I scripts/score_gluco.py MONO.csv MACRO.csv COMPARISON.csv METADATA.csv SUMMARY.json benchmark/paper_supp_dataset1_TA_effect.csv OUT.json

## Known limits
One run so far. Three of seven items saturate for careful runs. Gene symbols are not scored; the paper's table has symbols but the task gives only Ensembl IDs.
