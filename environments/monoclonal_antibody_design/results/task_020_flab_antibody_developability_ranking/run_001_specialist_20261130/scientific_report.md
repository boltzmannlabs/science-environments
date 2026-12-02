# Task 20: specialist run run_001_specialist_20261130

**Task:** `task_020_flab_antibody_developability_ranking`. **Scientific state:** `completed_with_reported_limitations`.

This adds a repository run record of existing Agent-Scientist execution. No sequence generation, model inference or accepted platform job was repeated during packaging.

## Performed methods and results

The retained [original report](raw/original_report.md) gives the actual methods, sample counts, numerical results and scientific limitations. Its original assertions are retained as provenance; the qualified interpretation below controls the comparisons in this added package.

Candidate inventory: original candidate table. Shortlist: retained original shortlist; eligibility follows the source report.

[Candidates](candidates.csv) · [Shortlist](shortlist.csv) · [Sequences](sequences.fasta) · [Metrics](metrics.csv) · [Original benchmark comparison](benchmark_comparison.csv)

## Earlier base runs versus this specialist record

No earlier structured run explicitly marked use_subagent=false is present in either supplied checkout. Published context is separate; no missing base score is fabricated.

A controlled experiment with identical underlying model, budget, inputs, scoring and independent repeats was not recorded. A method or protocol difference cannot be attributed causally to specialist delegation.

## Matched antibody reference and published benchmark

ProGen2-Small favorable-oriented r/rho/tau0.31804/0.38634/0.26376 below published0.56160/0.44928/0.30745. ESM2 second arm is not a published benchmark reproduction.

[Base versus specialist record](base_vs_specialist.json) · [Qualified reference finding](matched_reference_finding.json)

## Provenance and availability

Original native session: `20261129_110256_917dfe`. Original run/ledger root is preserved in [run.json](run.json). The source package contains the original task/benchmark snapshots, run-specific code and scientific inputs, actual stage specifications, numerical evidence, tool records and timestamped observable activity.

Missing values remain null or explicitly unavailable. Scientific completion, negative outcomes and scope blockers are distinct. Model checkpoints and bulk upstream dependencies remain external and are indexed in the execution records. All local original paths are provenance locations, not requirements to interpret the packaged numeric tables.

## Original numerical report (retained text)

# Report: VEGF / G6.31 expression ranking (task_020, run_001_subagent_20261129T105945Z)

## Objective and scope
Rank the released anti-VEGF G6.31 paired heavy/light variants in the pinned FLAb Koenig 2017 expression-enrichment dataset without redesign. Endpoint is expression enrichment only; binding, thermostability, immunogenicity and measured production yield are separate measurements and are not claimed here. Population = 4,275 actual complete pairs in `data/expression/koenig2017mutational_er_g6.csv` (source metadata's 4,276 is not authoritative; verified row count 4,275, all unique pairs).

## Inputs, isolation and freeze
- Pinned FLAb commit e05e3f0135783ffb7de412df6a1467e7a0031911 CSV: 1,093,769 bytes, sha256 7ec320e663f01f1bfeee9c62eb2520d602a11e3cf12d8ca93a714e89ccb48e4b.
- Scoring input (heavy/light/pair ID only): `src/.../inputs/scoring_panel/panel_unlabeled.csv`, sha256 9fc30db0c1b3a6db17241599e45c6ec273a9823eb563d8867b3638952822ac46. Labels restricted to `inputs/evaluation_labels/labels_restricted.csv`, sha256 7e8ccc92391a0c23e867e1385dd1ed20064b1420ec37d80d317487d1276a7146.
- Method, score direction, sign rule, deterministic top-20 rule and full panel were frozen in `src/.../code/method_freeze.json` (sha256 605d986b4395573024a0a906fe0f0d32d415d26d342e358a88bc9fc22e94fe24) before the label join. Rankings were frozen at 2026-11-29T13:51:22Z (`raw/ranking_freeze_manifest.json`); no label file was read by the scoring or freezing code. Honest disclosure: before dispatch MAIN saw only task/benchmark prose and published aggregate reference correlations; no per-variant experimental row was displayed or sent to any research worker. Per-variant labels were first read by `code/evaluate.py` after both freeze manifests existed.
- Stable IDs: `row_<source row>_<sha256(heavy|light)[:16]>`. All 4,275 rows scored successfully (0 failed) for both methods; 4,275 matched label rows.

## Methods performed
1. G1 ProGen2-Small (primary comparator anchor): FLAb pinned autoregressive token perplexity; heavy and light scored separately, mean = (H+L)/2; no GS linker; tokens restricted to ids 5..29 with one-token shift; seed 42; fp16 CUDA. Weights from public HF `hugohrban/progen2-small` (151M-class reproduction). Pinned upstream adapter had a syntax defect (7 missing closing parentheses); the MAIN compatibility repairs, failed pilot attempts and runtime-tokenizer adaptation are retained in `src/.../code/` and `raw/failed_attempts/`. This is a reproduction deviation, not a change to the scoring equation.
2. G2 ESM-2 150M (independent second workflow): FLAb pinned `esm2_150M_score` masked pseudo-perplexity, separate chains averaged; fp32 CUDA; seed 42. No published Koenig G6 expression comparator row exists for this model.
3. Both methods ran as 9 deterministic shards (final shard 275 rows) under shared RAM→GPU locks with measured 2 GiB reserve and one heavy GPU job at a time. Full-panel receipts are in `raw/full_panel_launch.log` and per-shard CSVs.

## Numeric findings (signed correlations with raw mean perplexity vs source fitness)
Favorable-positive orientation values in parentheses are explicitly the negative of the raw signed statistic; no absolute values were substituted. Point estimates, p-values and matched-row counts are in metrics.csv; this frozen evaluator produced no bootstrap intervals.

| Method | Pearson r (fav-pos) | Spearman rho (fav-pos) | Kendall tau-b (fav-pos) |
|---|---|---|---|
| G1 ProGen2-Small | -0.31804 (0.31804) | -0.38634 (0.38634) | -0.26376 (0.26376) |
| G2 ESM-2 150M | -0.46469 (0.46469) | -0.44202 (0.44202) | -0.30031 (0.30031) |

All p-values are finite and recorded in `metrics.csv`. Parent/WT control handling: the source CSV contains one row per mutation relative to G6.31 and no explicit WT row; no variant was excluded, and no control-vs-mutant improvement is claimed.

## Benchmark comparison
Published Koenig G6 Exp. ProGen2-Small (FLAb supplement; reference.md and pinned corr CSV): r 0.56160319, rho 0.44928032, tau 0.30744769 (table-rounded 0.56/0.45/0.31). Our G1 reproduction: 0.31804/0.38634/0.26376 in favorable-positive orientation — a real negative result relative to the published row (Pearson shortfall 0.244). G2: 0.46469/0.44202/0.30031, but no published Koenig G6 expression row exists for ESM-2 150M, so it is an independent calculated arm, not a benchmark win. Chain treatment and perplexity formula were matched to the pinned source before this comparison; remaining deviations are checkpoint provenance (public HF reproduction) and runtime-version adaptation.

## Selection and coverage
Frozen top-20 tables (`shortlist.csv`, `shortlist_G1_progen2_small.csv`, `shortlist_G2_esm2_150m.csv`, sha256 in ranking manifest) were chosen by lowest mean perplexity with deterministic source-row tie-break, before any label access. Four IDs overlap between G1 and G2 top-20. No sequence was redesigned; no fitted predictor or label-driven tuning was used.

## Artifacts
`run.json` (configuration/provenance), `candidates.csv` (4,275 complete pairs with both scores/ranks), `shortlist.csv` (40 rows: two methods × 20), `sequences.fasta` (8,550 H/L records), `metrics.csv`, `benchmark_comparison.csv`, `raw/` (shards, freeze manifest, evaluation native), `structures/` (not used: sequence-based endpoint, no structural model required).

Research hierarchy: antibody-specialist-v2 root sa-0-ad8f0062 → coordinator sa-0-4d3bf3c8 → leaf native IDs sa-0-f09f1244 (antigen), sa-1-209d1626 (tool scout), sa-0-d39c963d (workflow scientist), sa-2-56f6058a (benchmark analyst), sa-0-946b0f0f (preflight reviewer). Verified leaf JSON and hashes under `research/`, all 50 findings dispositioned in the ledger.

