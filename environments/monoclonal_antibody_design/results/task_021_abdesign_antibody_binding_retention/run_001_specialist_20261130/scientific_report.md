# Task 21: specialist run run_001_specialist_20261130

**Task:** `task_021_abdesign_antibody_binding_retention`. **Scientific state:** `completed_primary_ranking_preparation_sensitivity_unavailable`.

This adds a repository run record of existing Agent-Scientist execution. No sequence generation, model inference or accepted platform job was repeated during packaging.

## Performed methods and results

The retained [original report](raw/original_report.md) gives the actual methods, sample counts, numerical results and scientific limitations. Its original assertions are retained as provenance; the qualified interpretation below controls the comparisons in this added package.

Candidate inventory: original candidate table. Shortlist: retained original shortlist; eligibility follows the source report.

[Candidates](candidates.csv) · [Shortlist](shortlist.csv) · [Sequences](sequences.fasta) · [Metrics](metrics.csv) · [Original benchmark comparison](benchmark_comparison.csv)

## Earlier base runs versus this specialist record

No earlier structured run explicitly marked use_subagent=false is present in either supplied checkout. Published context is separate; no missing base score is fabricated.

A controlled experiment with identical underlying model, budget, inputs, scoring and independent repeats was not recorded. A method or protocol difference cannot be attributed causally to specialist delegation.

## Matched antibody reference and published benchmark

Parent-specific signed correlations are near zero/negative; cross-target paper ranges are not matched PD1 parent baselines. Preparation sensitivity undefined.

[Base versus specialist record](base_vs_specialist.json) · [Qualified reference finding](matched_reference_finding.json)

## Provenance and availability

Original native session: `20261129_110304_c1a82b`. Original run/ledger root is preserved in [run.json](run.json). The source package contains the original task/benchmark snapshots, run-specific code and scientific inputs, actual stage specifications, numerical evidence, tool records and timestamped observable activity.

Missing values remain null or explicitly unavailable. Scientific completion, negative outcomes and scope blockers are distinct. Model checkpoints and bulk upstream dependencies remain external and are indexed in the execution records. All local original paths are provenance locations, not requirements to interpret the packaged numeric tables.

## Original numerical report (retained text)

# Task 021 — PD-1 pembrolizumab (5GGS) / sasanlimab (6XKR) binding retention

Run ID: run_001_subagent_20261129T105945Z. Task root: /home/boltzmann10/new_agent_scienece_env/antibody_design/task_021_abdesign_antibody_binding_retention/run_004_final_20261129T163000Z.

## What was done
- Retrieved the ORIGINAL AbDesign release (`datasets_mut.csv` 8,857,834 B; `datasets_wt.csv` 330,478 B) from the provider Drive and quarantined `affinity`/`affinity_type` into `inputs/evaluator_only/labels.csv` before any scorer saw the panel.
- Froze the full 94-row population: 51 5GGS + 43 6XKR, all heavy-chain single-point HCDR3 substitutions, with paired VH/VL and WT IMGT maps. All 94 passed own-parent QC; no failures/exclusions. WT excluded from every correlation and from the shortlists.
- Built cleaned native complexes per parent with A=VH (renumbered 1..n), B=VL, C=PD-1 antigen (antigen sequence identity 1.0 to source WT record).
- Primary platform scorer (`stability-binding-ddg`) failed three terminal jobs (IDs recorded in `run.json`); after a named replacement review, scoring used the locally executable GearBind BindDDG 5-checkpoint ensemble on the same frozen panel and preparation. All 94 mutants were scored.
- Scores and per-parent top-10 were frozen in `inputs/score_freeze_receipt.json` at 2026-11-29T16:18:30Z, before the evaluator-only labels were joined. Score direction: oriented = -raw GearBind ddG. No label-driven sign, hyperparameter, eligibility or winner selection; no abs(r), relogging or calibration.

## Calculated findings (signed, WT excluded)
| Parent | n | Pearson r (95% CI) | Spearman rho (95% CI) |
|---|---:|---|---|
| 5GGS / pembrolizumab | 51 | 0.0117 (-0.3622, 0.3466) | -0.1129 (-0.3879, 0.1438) |
| 6XKR / sasanlimab | 43 | -0.1201 (-0.3191, 0.0970) | -0.1494 (-0.4345, 0.1388) |

Pooled (secondary only): Pearson r = -0.0060, n=94.
CIs: 2,000 bootstrap resamples, seed 21; scipy.stats 1.13.1; average-rank ties.

Preparation sensitivity (EP04) is **undefined**, not zero: only `cleaned_native_reference` was completed. The sidechain-remodelled and ABB2 tracks had no qualified compatible implementation, so no shared-mutant intersection across two preparations exists.

Top-10 per parent are in `shortlist.csv`, ranked by frozen oriented score with stable_id tie-break. The label is normalized ELISA retention, NOT Kd or binding ddG.

## Comparison scope
The benchmark reference's Spearman ~0.0–0.1 and FoldX Pearson ~0.3–0.5 are cross-target paper-wide approximations, not PD-1 parent baselines or thresholds. New parent-specific values above are the task-matched comparison. See `benchmark_comparison.csv`.

## Honest limitations
- Source label columns were necessarily present in the raw download; they were written only to the evaluator-only table and never to scorer inputs. No per-variant label value was printed to research/scorer workers.
- The local GearBind scorer is an open-source replacement after three terminal failures of the platform scorer; its ddG predictions are not AbDesign's original FoldX/DSMBind scores and are not calibrated to ELISA ratios.
- Mutant models use the native backbone with residue identity substituted; no side-chain repacking or ABB2 modelling was performed.
- These are computational rankings on released variants; no wet-lab validation is claimed.

## Artifacts
`run.json`, `candidates.csv`, `shortlist.csv`, `sequences.fasta`, `metrics.csv`, `benchmark_comparison.csv`, `structures/`, `raw/`.

