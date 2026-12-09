# Evaluation report — TASK-021 / run_001_gearbind_bindddg_20261129_110304_c1a82b

- **Task ID:** `TASK-021` (`task_021_abdesign_antibody_binding_retention`)
- **Run ID:** `run_001_gearbind_bindddg_20261129_110304_c1a82b`
- **Machine-readable record:** [`evaluation.json`](evaluation.json)
- **Evaluation method:** `AI` (rubric-grounded AI scoring from archived repository evidence)
- **Evaluator:** `Nagajyothi12345`
- **Evaluation status:** `completed` — means all four stages were assessed from available repository evidence (no `null` stage scores), **even when the underlying scientific execution was `partial` or failed**. It does **not** imply that the underlying scientific run completed successfully.
- **Underlying run execution status:** `completed` (from [`provenance.json`](provenance.json); record kind: `scientific_execution_archive`)

## Score summary

| Stage | Classification | Label | Regression (0–10) | Score justification |
|---|---:|---|---:|---|
| `hypothesis_generation` | 1 | Valid | 9.0 | per-parent tracking question, WT excluded; secondary endpoint pre-declared |
| `workflow_planning` | 1 | Correct | 9.0 | labels quarantined, EP01-EP06 predefined, freeze-before-join receipt |
| `workflow_execution` | 1 | Successful | 8.0 | platform scorer failed thrice; reviewed GearBind replacement scored 94 |
| `outcome` | 1 | Accepted | 8.0 | near-zero correlations with CIs; EP04 null with undefined_reason |

## Run context

**Record 1**  Completed specialist ranking with a missing secondary endpoint · specialist.
**Verified session**  `task21_subagent` · `20261129_110304_c1a82b`.
**Chat-to-result support**  Yes.

## 1. Hypothesis generation — Valid (`classification: 1`, `regression: 9.0/10`)

**Score justification:** per-parent tracking question, WT excluded; secondary endpoint pre-declared

**Evidence & limitations:** Cited: [task definition](../../../tasks/TASK-021-abdesign-antibody-binding-retention/task.md), [benchmark definition](../../../benchmark/definitions/TASK-021/reference.md), [workflow record](../../../runs/TASK-021/run_001_gearbind_bindddg_20261129_110304_c1a82b/workflow.md), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-021/run_001_gearbind_bindddg_20261129_110304_c1a82b/logs/agent_scientist_log.md), [scientific report](scientific_report.md). Limitations: All primary stage artifacts are present in the repository.

Would a predicted binding ΔΔG for each HCDR3 substitution, oriented so that stabilizing is favorable, track parent-normalized ELISA retention within the pembrolizumab and sasanlimab mutant panels?

The specialist asked whether a structure-based binding change predicted on the cleaned native PD-1 complex would order the 94 released single-point HCDR3 variants of pembrolizumab (5GGS) and sasanlimab (6XKR) in the same direction as the AbDesign release's same-plate parent-normalized ELISA retention ratios, evaluated per parent with the WT excluded. The benchmark reference reports only cross-target discussion ranges (collective Spearman ≈ 0.0–0.1, FoldX Pearson ≈ 0.3–0.5), so the task-matched test was the new parent-specific correlation rather than a threshold. A secondary question, whether the ranking changes across structural preparations, was pre-declared as a separate endpoint that requires at least two completed preparations.

## 2. Workflow planning — Correct (`classification: 1`, `regression: 9.0/10`)

**Score justification:** labels quarantined, EP01-EP06 predefined, freeze-before-join receipt

**Evidence & limitations:** Cited: [run configuration](../../../config/tasks/TASK-021/run_001_gearbind_bindddg_20261129_110304_c1a82b.json), [workflow record](../../../runs/TASK-021/run_001_gearbind_bindddg_20261129_110304_c1a82b/workflow.md), [input manifest](../../../runs/TASK-021/run_001_gearbind_bindddg_20261129_110304_c1a82b/input_manifest.json), [run code (`original/code/s00_acquire_panel.py`)](../../../runs/TASK-021/run_001_gearbind_bindddg_20261129_110304_c1a82b/code/original/code/s00_acquire_panel.py), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-021/run_001_gearbind_bindddg_20261129_110304_c1a82b/logs/agent_scientist_log.md). Limitations: All primary stage artifacts are present in the repository.

Quarantined the release label columns before any scorer saw the panel, froze a 94-row population with paired chains and WT IMGT maps, and pre-specified parent-resolved endpoints with a freeze-before-join barrier.

The plan retrieved the original AbDesign release (`datasets_mut.csv` 8,857,834 bytes; `datasets_wt.csv` 330,478 bytes) from the provider Drive and moved `affinity`/`affinity_type` into `inputs/evaluator_only/labels.csv`. The frozen panel was 94 rows, 51 for 5GGS and 43 for 6XKR, all heavy-chain single-point HCDR3 substitutions with paired VH/VL; all 94 passed own-parent QC with no exclusions. Cleaned native complexes were built per parent with A = VH renumbered 1..n, B = VL, C = PD-1 antigen (antigen identity 1.0 to the source WT record), with PDB repair and antigen-addition scripts retained. The score direction was fixed as `oriented_score = -raw GearBind ddG` and a per-parent top-10 rule (descending oriented score, `stable_id` tie-break) was written into the freeze receipt. Endpoints EP01 (signed Pearson per parent), EP02 (signed Spearman per parent), EP03 (pooled, secondary only), EP04 (preparation-sensitivity delta), EP05 (top-10 count) and EP06 (QC count) were defined in advance with controls `same-parent-WT-excluded`.

## 3. Workflow execution — Successful (`classification: 1`, `regression: 8.0/10`)

**Score justification:** platform scorer failed thrice; reviewed GearBind replacement scored 94

**Evidence & limitations:** Cited: [provenance record](provenance.json), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-021/run_001_gearbind_bindddg_20261129_110304_c1a82b/logs/agent_scientist_log.md), [execution log (`execution_summary.md`)](../../../runs/TASK-021/run_001_gearbind_bindddg_20261129_110304_c1a82b/logs/execution_summary.md), [run code (`original/code/s00_acquire_panel.py`)](../../../runs/TASK-021/run_001_gearbind_bindddg_20261129_110304_c1a82b/code/original/code/s00_acquire_panel.py), [result package report](REPORT.md). Limitations: All primary stage artifacts are present in the repository.

Three platform Stability-Binding DDG jobs failed terminally, a reviewed GearBind replacement scored all 94 variants, and scores were frozen 95.5 s before the label join.

The platform scorer `stability-binding-ddg` failed three terminal jobs: `6b0c0f36…` (chain A not found on nonstandard PDB columns), `6b0c477c…` (remote StaB-ddG runner `CalledProcessError`) and `6b0c4c9e…` (same error after the PD-1 chain was added). After a named replacement review the run used the locally executable GearBind BindDDG 5-checkpoint ensemble on the same frozen panel; a pilot scored 3 of 3 5GGS mutants without labels and confirmed raw negative = stabilizing. Both parent groups were then scored in full (51 + 43 = 94, `failed` 0). `score_freeze_receipt.json` froze raw and oriented scores and the per-parent top-10 at 2026-11-29T16:18:30Z; the evaluator join in `validation_results.json` is timestamped 16:20:06Z. The ledger records eight completed stages: `s0-acquire`, `s1-qc`, `s2-freeze`, `s3-score-5ggs`, `s3-score-6xkr`, `s4-evaluate`, `s4-freeze-scores`, `s5-package`. The independent reviewer (`monoclonal-evidence-reviewer-v2`, `sa-0-008b2b23`) recomputed every value from `frozen_scores.csv` joined to `labels.csv` to about 14 decimals, verified the 94/20/8-row counts and the freeze-before-join ordering, confirmed EP04 is null rather than zero, and returned `accept_with_notes` with two non-scientific provenance warnings (an unverifiable composite results-digest hash and a `created_at_utc`-only difference between two `run.json` copies) plus an informational note that an earlier sign-convention conflict concerned the failed platform scorer, not the GearBind scores actually used.

## 4. Outcome — Accepted (`classification: 1`, `regression: 8.0/10`)

**Score justification:** near-zero correlations with CIs; EP04 null with undefined_reason

**Evidence & limitations:** Cited: [result package report](REPORT.md), [scientific report](scientific_report.md), [provenance record](provenance.json), [shortlist](shortlist.csv), [candidates table](candidates.csv), [metrics table](metrics.csv), [benchmark comparison (`specialist_vs_reference.md`)](../../../benchmark/evaluation/TASK-021/comparisons/specialist_vs_reference.md). Limitations: All primary stage artifacts are present in the repository.

Parent-specific signed correlations were near zero or negative (5GGS Pearson 0.0117, Spearman −0.1129; 6XKR Pearson −0.1201, Spearman −0.1494) and the preparation-sensitivity endpoint stayed undefined.

For pembrolizumab (n = 51) the oriented GearBind score gave Pearson 0.0117 (95% CI −0.3622 to 0.3466, p = 0.935) and Spearman −0.1129 (−0.3879 to 0.1438, p = 0.430); for sasanlimab (n = 43) Pearson −0.1201 (−0.3191 to 0.0970, p = 0.443) and Spearman −0.1494 (−0.4345 to 0.1388, p = 0.339). The pooled secondary Pearson was −0.0060 (n = 94). Intervals came from 2,000 bootstrap resamples at seed 21. EP04 is recorded as null with `undefined_reason` "Only one preparation completed", because the sidechain-remodelled and ABB2 tracks had no qualified implementation and no shared-mutant intersection across two preparations exists. The benchmark comparison lists the paper's Spearman ≈ 0.0–0.1 and FoldX Pearson ≈ 0.3–0.5 as `source_reported_context` explicitly not PD-1 baselines. `matched_reference_finding.json` carries `matched_reference_numeric_gain: false` and `confirmed_paper_equivalent_benchmark_win: false`; `base_vs_specialist.json` has `base_runs: []`, status `no_packaged_base_agent_run` and `controlled_harness_superiority_established: false`. The package delivers 94 candidates, a 20-row shortlist (10 per parent), 8 metric rows, 188 FASTA records and two parent complexes with chains A/VH, B/VL, C/PD-1.


**Table key.** 1 means the stage fully meets the task requirements. 0 means some requirement is unmet or unverified. The score table shows partial credit.

## Supporting repository evidence

- [Task definition](../../../tasks/TASK-021-abdesign-antibody-binding-retention/task.md)
- [Benchmark definition](../../../benchmark/definitions/TASK-021/reference.md)
- [Run configuration](../../../config/tasks/TASK-021/run_001_gearbind_bindddg_20261129_110304_c1a82b.json)
- [Workflow record](../../../runs/TASK-021/run_001_gearbind_bindddg_20261129_110304_c1a82b/workflow.md)
- [Input manifest](../../../runs/TASK-021/run_001_gearbind_bindddg_20261129_110304_c1a82b/input_manifest.json)
- [Execution log (`agent_scientist_log.md`)](../../../runs/TASK-021/run_001_gearbind_bindddg_20261129_110304_c1a82b/logs/agent_scientist_log.md)
- [Execution log (`execution_summary.md`)](../../../runs/TASK-021/run_001_gearbind_bindddg_20261129_110304_c1a82b/logs/execution_summary.md)
- [Run code (`original/code/s00_acquire_panel.py`)](../../../runs/TASK-021/run_001_gearbind_bindddg_20261129_110304_c1a82b/code/original/code/s00_acquire_panel.py)
- [Run code (`original/code/s01_freeze_panel.py`)](../../../runs/TASK-021/run_001_gearbind_bindddg_20261129_110304_c1a82b/code/original/code/s01_freeze_panel.py)
- [Run code (`original/code/s01b_repair_pdb.py`)](../../../runs/TASK-021/run_001_gearbind_bindddg_20261129_110304_c1a82b/code/original/code/s01b_repair_pdb.py)
- [Run code (`original/code/s01d_add_antigen.py`)](../../../runs/TASK-021/run_001_gearbind_bindddg_20261129_110304_c1a82b/code/original/code/s01d_add_antigen.py)
- [Run code (`original/code/s02_freeze_scores.py`)](../../../runs/TASK-021/run_001_gearbind_bindddg_20261129_110304_c1a82b/code/original/code/s02_freeze_scores.py)
- [Run code (`original/code/s03_evaluate.py`)](../../../runs/TASK-021/run_001_gearbind_bindddg_20261129_110304_c1a82b/code/original/code/s03_evaluate.py)
- [Result package report](REPORT.md)
- [Scientific report](scientific_report.md)
- [Provenance record](provenance.json)
- [Shortlist](shortlist.csv)
- [Candidates table](candidates.csv)
- [Metrics table](metrics.csv)
- [Benchmark comparison](benchmark_comparison.csv)
- [Archived run metadata](run.json)
- [Task benchmark comparison (`specialist_vs_reference.md`)](../../../benchmark/evaluation/TASK-021/comparisons/specialist_vs_reference.md)
