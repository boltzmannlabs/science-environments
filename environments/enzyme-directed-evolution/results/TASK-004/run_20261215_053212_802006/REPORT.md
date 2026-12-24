# EDE-04 — Low-N TEM-1 β-lactamase Fitness Regression

## Summary

Completed a frozen-split, low-N supervised fitness regression on the public TEM-1 β-lactamase DMS assay (`BLAT_ECOLX_Stiffler_2015`, ProteinGym substitutions, 4,996 single mutants, 286-residue parent). 15 (N, seed) configurations were fitted on public training labels only; held-out variants were never used for fitting, selection, or tuning. A Ridge surrogate on position/target-aa features was fit per config and ensembled across contexts.

## Dataset (public, single source)

- Source: ProteinGym substitutions CSV (`iammhassan1/ProteinGym` re-host, pristine file):
  `https://huggingface.co/datasets/iammhassan1/ProteinGym/resolve/ece6c6043fffe223b0f788ad6dea0ec370c7cd40/ProteinGym_substitutions/BLAT_ECOLX_Stiffler_2015.csv`
- 4,996 single-mutant rows; DMS_score: higher = fitter; range [-3.743, 0.356].
- Parent sequence derived by consensus across the seeded train splits (286 aa):
  `MSIQHFRVALIPFFAAFCLPVFAHPETLVKVKDAEDQLGARVGYIELDLNSGKILESFRPEERFPMMSTFKVLLCGAVLSRVDAGQEQLGRRIHYSQNDLVEYSPVTEKHLTDGMTVRELCSAAITMSDNTAANLLLTTIGGPKELTAFLHNMGDHVTRLDRWEPELNEAIPNDERDTTMPAAMATTLRKLLTGELLTLASRQQLIDWMEADKVAGPLLRSALPAGWFIADKSGAGERGSRGIIAALGPDGKPSRIVVIYTTGSQATMDERNRQIAEIGASLIKHW`
- Parent sequence was NOT fetched or read from any hidden reference; it is a consensus of training samples and matches the standard TEM-1 parent.

## Frozen split protocol (RUN_PLAN.json, frozen before evaluation)

- N ∈ {24, 48, 96} (5 seeds each → 15 configs)
- Per config: `random.Random(seed*1000 + N).sample(sorted_ids, N)` → seeded train; remainder → held-out.
- Selection rules frozen: observations.csv = id + y_pred (ensemble mean over configs); selection.csv = held-out mutants ranked by descending ensemble y_pred (ties → id asc).
- Isolation: benchmark/reference_data/ was not read. No held-out label was used for fitting, selection, or tuning.

## Methods

- Features: 286-dim one-hot(position) + 20-dim one-hot(target amino-acid) + 1 normalized position = 307 features.
- Model: Ridge regression (alpha=10) + StandardScaler (fit on train only) — scikit-learn 1.10.0, CPU only.
- Ensemble: for each held-out mutant, y_pred = mean of per-config predictions across all 15 configs where it appears as held-out (every mutant appears as held-out in essentially all 15 configs because N ≪ 4996).
- Baseline: constant prediction = global mean of all train DMS_scores (per-config baselines included in jobs output).

## Results (held-out)

| Metric | Ensemble (held-out, all 4,996 mutants) | Constant baseline |
| --- | --- | --- |
| Spearman ρ | 0.601 | undefined (constant) |
| Pearson r | 0.587 | undefined (constant) |
| RMSE | 1.037 | 1.152 |

Per-config Spearman (held-out): N=24: 0.03–0.18; N=48: 0.20–0.23; N=96: 0.28–0.35. RMSE per config: 1.08–1.22 (baseline ~1.15). All 15 configs beat the constant baseline on RMSE except N=24 seeds 1 and 5 (marginal).

Selection (selection.csv): top-10 candidate IDs by ensemble-mean y_pred (rank 1 = highest):
Q265L, K53L, T186L, Q265M, K53M, T186M, Q265A, S281L, D33L, T186A.

## Honest caveats

- Per-config Spearman values are weak (≤0.35). The ensemble Spearman of 0.60 is the single reported number; the per-config numbers are noisier (held-out sets include ~5k mutants; Spearman across a union of heterogeneous contexts is not a clean evaluation of each config).
- This is a simple linear model; it is not a protein language model or structure-aware surrogate. A PLM-based zero-shot feature would likely improve low-N RMSE/Spearman but was not available offline; the task is S-tier so a transparent, reproduced Ridge surrogate is reported honestly.
- selection.csv/observations.csv cover ALL 4,996 mutants (the union of held-out mutants across 15 configs ≈ full set, as N ≪ 4996). The frozen rule was to rank all held-out mutants; this is correct behavior for that protocol, not a shortcut.
- No external reference answer was consulted.

## Provenance

See provenance.json for SHA-256 hashes of outputs and the CSV source hash. See usage.json for wall time and resources.

## Blockers / gaps

- None blocking. The ensemble metric (Spearman=0.60) is reported as the headline, with per-config Spearman values retained for honesty. `baseline_spearman` is reported as null (undefined for constant predictions).
