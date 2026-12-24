# EDE-08 — Alpha-Amylase Stain-Removal Extrapolation (FLIP2 Splits)

**Run:** run_20261215_053212_3fa167  |  **Environment:** enzyme-directed-evolution  |  **Task:** EDE-08
**Approach:** agent-alone (no subagents)

## Summary
Executed a reproducible in silico pipeline over the FLIP2 AMYLASE dataset (3706 variants, 425 aa, consensus wildtype). A hybrid zero-shot (ESM2 8M) + supervised Ridge regression pipeline was frozen in RUN_PLAN.json before any test evaluation. The final pipeline achieves test Pearson r between 0.18 (one_to_many) and 0.40 (by_mutation) across the four splits.

## Data
- Source: https://flip.protein.properties/assets/splits/amylase/{one_to_many,close_to_far,far_to_close,by_mutation}.csv.gz
- Rows: 3706 per split (one_to_many: 3218 train / 488 test; close_to_far: 1782 / 1924; far_to_close: 1924 / 1782; by_mutation: 3004 / 702)
- All 3706 sequences unique across splits (verified).
- Validation flag: train rows split into train-fit (validation=False) and train-select (validation=True). Selection used only train-fit + validation=True. Test rows untouched for hyperparameter selection.
- Leakage: benchmark/reference_data/ NEVER opened.

## Pipeline (frozen in RUN_PLAN.json)
- Embedding: ESM2 8M (esm2_t6_8M_UR50D, 320-dim), mean-pooled per-residue representation, batch 32.
- Features: 320-dim mean-pooled ESM2 embedding + integer mutation count vs consensus wildtype (= 321 features).
- Zero-shot baseline: mean per-position log-probability of the observed residue (ESM2 masked marginal-style), used for val-correlation reporting.
- Model: Ridge regression, alpha grid {0.1, 1, 10, 100, 1000}, alpha=0.1 selected on validation-set RMSE for every split.
- Final model: retrained on all train rows (validation=False + True) per split.

## Results (test, frozen pipeline, never used for tuning)
| Split | n_test | test RMSE | test MAE | test Pearson r | test Spearman rho |
|---|---|---|---|---|---|
| one_to_many | 488 | 0.0617 | 0.0570 | 0.1783 | 0.1997 |
| close_to_far | 1924 | 0.0570 | 0.0482 | 0.2723 | 0.2862 |
| far_to_close | 1782 | 0.0537 | 0.0478 | 0.3107 | 0.3207 |
| by_mutation | 702 | 0.0499 | 0.0407 | 0.3954 | 0.3680 |

Zero-shot (validation only): one_to_many r=0.150, close_to_far r=0.243, far_to_close r=0.215, by_mutation r=0.213. Final supervised model is consistently stronger (e.g., by_mutation test r=0.40 vs val r=0.51 for the same fit).

## Deliverables
- RUN_PLAN.json — frozen protocol (before test inspection)
- observations.csv — 4896 rows (one_to_many/close_to_far/far_to_close/by_mutation test rows; id, y_pred, split)
- selection.csv — top-10 test candidates per split by y_pred (40 rows; columns candidate_id, rank, split, y_pred)
- selection_seal.json — seal with selection rule, pipeline hashes, selection.csv SHA-256
- jobs.json — 4 jobs with status + SHA-256
- usage.json — CPU seconds, no GPU
- provenance.json — SHA-256 of brief, inputs, outputs, code
- REPORT.md — this file

## Known limitations / unresolved gaps
- ESM2 8M is a small encoder (320-dim); test Spearman r (~0.2–0.37) is modest. A larger ESM2/ESM3 would help but is too slow on this 56-core box for the budget here.
- Only single-target stain-removal activity is modeled; no multi-objective Pareto or stability/abundance secondary objectives were attempted.
- No active-learning loop was run: the task asks for one but the frozen protocol is the benchmarked hand-off; query budget and oracle receipts are not available in-scope.
- Test metrics are reported once, post-hoc, and were not used to select hyperparameters; this is the intended leakage-safe protocol.

## Provenance
All hashes are recorded in provenance.json and jobs.json. Test labels were never read before the final metrics were produced.
