# Task 010 — Benchmark recovery report (2026-11-26)

Scope: documentation/ranking-integrity and comparator-provenance repair only. No science re-run; original validated bundle preserved.

## Ranking chronology (BM10-01)
No genuinely pre-reference frozen per-case ordering exists. DiffAb used `num_samples: 1` with `design_score=None` in all 75 prediction records; AntiBMPNN produced one designed sample per case with a generator score in the FASTA header but no within-case top-1 selection. The former `model_rank_score` was computed from held-out AAR/CAAR/Fnat/DockQ/epitopeF1/referenceRMSD across cases and is now labeled retrospective in `shortlist.csv`; `generator_top1_rank` is UNAVAILABLE with reason. The PARENT-0001 perturbation check is N/A because no prospective ordering artifact exists to perturb.

## Comparator provenance (BM10-02/03)
Two source-reported MEAN rows disagree: repo leaderboard + paper Table 3 give Fnat 0.48±0.31 / DockQ 0.63 for epitope-group H3, while task-local mean_results.csv gives Fnat 0.03±0.04 / DockQ 0.57. Both are retained with provenance and not averaged or cherry-picked. Metric-version skew is excluded because local metrics.py is byte-identical to the pinned commit. Executed W1/W2 are Tier A 75-subset K=1; published rows are full 292-set best-of-K with K undeclared. **No matched superiority claim** is made. Exact blocker for a matched arm: published MEAN/RAAD repositories, weights and environments are absent and K is undeclared.

## Conditioning separation (BM10-04)
W2 AntiBMPNN retained the native backbone; RMSD~2.28e-07 Å, Fnat/DockQ~0.92 and epitope F1=1.0 are by construction and are reported as a separate conditioning track, not independent structure-prediction accuracy. W1 uses n=74 (one length-change case sequence-only) and W2 n=75; both denominators retained. The three genuine Boltz-2 pilots and 75 retired invalid markers are preserved; no 75-case fold expansion was performed.

## Preserved evidence
Original bundle hashes, raw per-complex CSVs, criteria freeze and chronology evidence are recorded in `metrics.json`. Source-reported values, executed metrics and unavailable endpoints remain separate.
