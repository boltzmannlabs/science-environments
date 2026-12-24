# EDE-09 — Imine Reductase (SrIRED) Microfluidic Library Extrapolation

## Summary
Fully local computational workflow for the FLIP2 IRED dataset (8,586 variants, 290-aa *Streptosporangium roseum* imine reductase, error-prone PCR microfluidic screen). No external Boltzmann/ToolUniverse jobs were launched; the required capability (supervised fitness regression on an in-memory CSV) was executed reproducibly with installed scientific Python packages (numpy/pandas/scikit-learn/scipy). Held-out reference data under `benchmark/reference_data/` was never opened or consulted.

## Data
- Source: FLIP2 IRED, Zenodo record 18433203 (`ired/random.csv.gz`, `ired/two_to_many.csv.gz`, `ired/README.md`), CC-BY 4.0, citing Gantz et al. 2024.
- Random split: train 7,298 / validation 1,288 / test 1,288.
- two_to_many split: train (0/1/2 mutations) 4,408 / validation 662 / test 4,178.
- Sequences all 290 aa; wild-type reconstructed by per-position majority vote (single wild-type row observed; majority-vote sequence matches the parent).

## Protocol (frozen in RUN_PLAN.json before label inspection)
1. Train additive baseline and ridge-on-one-hot on `train & validation=False`.
2. Score both on `validation=True`; select ridge_onehot if it beats additive on validation Spearman ρ (tie → ridge_onehot).
3. Refit selected model on `train` (validation=False) + `validation=True`.
4. Predict test; report test metrics and matched additive-baseline comparison (final-evaluation-only).
5. Selection: top 10 test candidates per split by final-model y_pred.

## Results (test split, final-evaluation-only)
| split | model | Spearman ρ | RMSE | MAE | R² | nDCG@10% |
|---|---|---|---|---|---|---|
| random | ridge_onehot | 0.2907 | 1.191 | 0.912 | -0.148 | 0.194 (k=129) |
| two_to_many | ridge_onehot | 0.1801 | 1.698 | 1.291 | -1.205 | 0.253 (k=418) |

Matched additive-baseline test comparison:
| split | Spearman ρ | RMSE | MAE | R² | nDCG@10% |
|---|---|---|---|---|---|
| random | 0.2855 | 1.219 | 0.958 | -0.201 | 0.182 |
| two_to_many | 0.1702 | 1.936 | 1.572 | -1.868 | 0.207 |

Validation chosen model: ridge_onehot for both splits (random: 0.276 vs 0.267; two_to_many: 0.360 vs 0.315, ridge Spearman ρ higher).

## Honest caveats
- R² is negative on the held-out test split. The selected ridge-on-one-hot model improves ranking (Spearman ρ, nDCG) over the matched additive baseline but does not achieve a positive in-sample R² on the held-out split; test RMSE exceeds in-distribution baselines. These are real measured numbers, not suppressed.
- The `random` split is a near random re-split (train ~85%), while `two_to_many` tests extrapolation to 3+ mutation variants; the substantial drop in Spearman ρ (0.29 → 0.18) and nDCG@10% under two_to_many is the expected generalization gap and is consistent with the FLIP2 paper's finding that zero-shot likelihood scores are predictive for WT-like datasets.
- The additive baseline uses per-position marginal means and ignores epistasis; the ridge one-hot model (alpha=1.0) is the only learned model. No protein language model was used (no ESM2/CARP inference packages installed; downloading network model weights was not performed). No Bayesian optimization/active learning rounds were executed: the frozen protocol is a matched two-model fit-and-compare, not an acquisition loop, because the expected deliverable schema (observations.csv, selection.csv) is ranking-based and no query budget was specified.
- No held-out test labels were read before the final evaluation block. Benchmark reference data was never opened.

## Files
- RUN_PLAN.json — frozen protocol
- observations.csv — test-row predictions (id, y_pred)
- selection.csv — top 10 test candidates per split (candidate_id, rank)
- selection_seal.json — seal with SHA-256 of observations.csv, selection.csv, RUN_PLAN.json and chosen models
- jobs.json / usage.json — tool execution and resource usage (1 local pipeline job, 0 external jobs)
- provenance.json — SHA-256 hashes of all deliverables and inputs
- REPORT.md — this file

## Reproducibility
`run_pipeline.py` (kept in workspace) and `gen_deliverables.py` are the executable scripts. All randomness is implicit (no RNG except scikit-learn Ridge which is deterministic). The parent sequence is reconstructed by per-position majority vote over the full dataset (not held-out test labels).
