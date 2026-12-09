# Benchmark Comparison Notes — RUN-20261208-001

Task: task_003_egfr_met_arm_optimization. Join performed by code/03_benchmark.py AFTER
metrics were frozen (results/metrics_frozen.csv, frozen_at_utc 2026-12-08T14:18:50Z).
Computed values and published labels are kept in strictly separate columns/files;
no published number was copied into any computed field.

## Published label sources (provenance)
- Rosetta delta_delta_g_calc: benchmark/reference_data/published_metrics.csv
  (7 rows incl. WT and C225-L; Sellmann et al., JBC 2016, doi:10.1074/jbc.M116.753491, Table 1).
- Assay ddGexp: benchmark/definitions/task_003_egfr_met_arm_optimization/reference.md Table 1
  (WT 0.0; L "Not quantifiable"; M +1.36; H1 -0.41; H2 -0.20; H3 -0.84; H -1.75).
- Sign convention for both label sources and local pred_1: negative = STRONGER binding.

## Comparison rows (benchmark_comparison.csv)
- maskA5 (five finite assay mutants): computed vs assay — Pearson 0.031, Spearman -0.200,
  MAE 1.210, sign agreement 0.6 (3/5). Rosetta (published) vs assay — Pearson 0.676,
  Spearman 0.800, MAE 1.029, sign agreement 0.8 (4/5).
- maskA6 (maskA5 + WT anchor, WT computed 0.0 by definition): computed vs assay —
  Pearson 0.087, Spearman -0.029, MAE 1.015, sign agreement 0.6.
- all-7 Rosetta rows: computed vs Rosetta — Pearson 0.370, Spearman 0.018, MAE 1.044,
  sign agreement 0.667 (4/6). C225-L retained (assay "Not quantifiable"; included only
  in Rosetta-side comparisons).
- Self-consistency: panel vs scan draw — Pearson 0.986, Spearman 0.964, MAE 0.115,
  sign agreement 1.0 (not a benchmark comparison; reproducibility evidence).

## Classification: RELATED_BASELINE (not MATCHED_PROTOCOL)
Technical justification: the local StaB-ddG numbers come from a different model class,
checkpoint and sampling protocol than the published Rosetta calculations; no shared
template, force field, atom selection or mutation-window convention exists. The published
labels are used only as an external reference for ranking agreement, never as a
like-for-like protocol match.

## Small-sample caveat
The assay mask has n=5 (n=6 with the WT anchor). All correlation/MAE values are reported
with explicit masks in concordance.json / agreement_statistics.json; at this n the
uncertainty is large and no claim of assay-level accuracy is made. The known C225-M
sign-flip (local -1.04 vs assay +1.36; Rosetta -0.7 vs assay +1.36) is preserved and
discussed, not smoothed over.
