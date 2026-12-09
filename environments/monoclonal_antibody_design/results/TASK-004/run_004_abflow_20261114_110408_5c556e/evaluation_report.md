# Evaluation report — TASK-004 / run_004_abflow_20261114_110408_5c556e

- **Task ID:** `TASK-004` (`task_004_lcat_reference_fab_cdrh3_reconstruction`)
- **Run ID:** `run_004_abflow_20261114_110408_5c556e`
- **Machine-readable record:** [`evaluation.json`](evaluation.json)
- **Evaluation method:** `AI` (rubric-grounded AI scoring from archived repository evidence)
- **Evaluator:** `Nagajyothi12345`
- **Evaluation status:** `completed` — means all four stages were assessed from available repository evidence (no `null` stage scores), **even when the underlying scientific execution was `partial` or failed**. It does **not** imply that the underlying scientific run completed successfully.
- **Underlying run execution status:** `completed` (from [`provenance.json`](provenance.json); record kind: `scientific_execution_archive`)

## Score summary

| Stage | Classification | Label | Regression (0–10) | Score justification |
|---|---:|---|---:|---|
| `hypothesis_generation` | 1 | Valid | 9.0 | Numeric per-CDR targets from published Table 2 pre-decided |
| `workflow_planning` | 1 | Correct | 8.0 | Frozen ordering, evaluator extended to full CDR list |
| `workflow_execution` | 1 | Successful | 8.0 | One candidate, full endpoints, Table-2 rescoring recorded without regeneration |
| `outcome` | 1 | Accepted | 8.0 | Per-CDR profile evidenced; panel below aggregate disclosed |

## Run context

**Record 4**  Completed single-case route · normal agent.
**Chat-to-result support**  Yes · record 11.

## 1. Hypothesis generation — Valid (`classification: 1`, `regression: 9.0/10`)

**Score justification:** Numeric per-CDR targets from published Table 2 pre-decided

**Evidence & limitations:** Cited: [task definition](../../../tasks/TASK-004-lcat-reference-fab-cdrh3-reconstruction/task.md), [benchmark definition](../../../benchmark/definitions/TASK-004/reference.md), [workflow record](../../../runs/TASK-004/run_004_abflow_20261114_110408_5c556e/workflow.md), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-004/run_004_abflow_20261114_110408_5c556e/logs/agent_scientist_log.md), [scientific report](scientific_report.md). Limitations: All primary stage artifacts are present in the repository.

AbFlow's released multi-CDR model was expected to reconstruct all six CDRs of 5BV7 from the masked input and reproduce the paper's Table 2 per-CDR RMSD profile.

The hypothesis was that the multi-CDR AbFlow checkpoint, given the 5BV7 Fab with the six CDRs masked, would generate one candidate whose per-CDR Kabsch CA RMSDs (H1, H2, H3, L1, L2, L3) land near the published Table 2 means (0.63, 0.55, 1.83, 0.64, 0.25, 0.65 A) and whose whole-structure TMscore, lDDT and DockQ approach the published full-atom aggregate (0.9707, 0.8151, 0.4310). The Table 2 track was declared as a separate protocol from the H3-only Table 1 track; the deliverable was one candidate with sequence, structural and per-CDR recovery measurements.

## 2. Workflow planning — Correct (`classification: 1`, `regression: 8.0/10`)

**Score justification:** Frozen ordering, evaluator extended to full CDR list

**Evidence & limitations:** Cited: [run configuration](../../../config/tasks/TASK-004/run_004_abflow_20261114_110408_5c556e.json), [workflow record](../../../runs/TASK-004/run_004_abflow_20261114_110408_5c556e/workflow.md), [input manifest](../../../runs/TASK-004/run_004_abflow_20261114_110408_5c556e/input_manifest.json), [run code (`build_run.py`)](../../../runs/TASK-004/run_004_abflow_20261114_110408_5c556e/code/build_run.py), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-004/run_004_abflow_20261114_110408_5c556e/logs/agent_scientist_log.md). Limitations: All primary stage artifacts are present in the repository.

The workflow was multi-CDR AbFlow generation of one candidate, frozen ordering, and the authors' evaluator extended to the full CDR list for Table-2-grade per-CDR Kabsch RMSD.

Stage 1 prepared the masked 5BV7 input with all six CDRs removed. Stage 2 ran the released multi-CDR AbFlow model locally to generate one candidate, with ordering frozen before evaluation. Stage 3 scored sequence recovery (AAR/CAAR on H3), whole-structure agreement (TMscore, lDDT, DockQ) and in-place plus aligned H3 RMSD with the authors' evaluator. The run_012 chat later re-scored the same candidate with the full CDR list to produce the Table-2 rows (H1 0.61, H2 0.53, H3 2.63, L1 0.78, L2 0.12, L3 2.08 A), confirming the Kabsch definition (H1/H2 ratios 0.96), and recorded the result in run_004's benchmark_comparison.csv, report, config (tool_call mc4b) and raw metrics.

## 3. Workflow execution — Successful (`classification: 1`, `regression: 8.0/10`)

**Score justification:** One candidate, full endpoints, Table-2 rescoring recorded without regeneration

**Evidence & limitations:** Cited: [provenance record](provenance.json), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-004/run_004_abflow_20261114_110408_5c556e/logs/agent_scientist_log.md), [execution log (`execution_summary.md`)](../../../runs/TASK-004/run_004_abflow_20261114_110408_5c556e/logs/execution_summary.md), [run code (`build_run.py`)](../../../runs/TASK-004/run_004_abflow_20261114_110408_5c556e/code/build_run.py), [result package report](REPORT.md). Limitations: All primary stage artifacts are present in the repository.

The multi-CDR model generated one candidate scoring AAR 0.4211, CAAR 0.2500, TMscore 0.9593, lDDT 0.7686 and DockQ 0.3450, with per-CDR Kabsch RMSD from 0.12 A (L2) to 2.63 A (H3).

The single candidate's endpoints were AAR H3 0.4211, CAAR 0.2500, TMscore 0.9593, lDDT 0.7686, in-place H3 RMSD 19.8398 A, aligned H3 RMSD 2.6302 A and DockQ 0.3450. Per-CDR Kabsch RMSDs were H1 0.6063, H2 0.5307, H3 2.6302, L1 0.7824, L2 0.1248 and L3 2.0849 A, against published Table 2 means of 0.63, 0.55, 1.83, 0.64, 0.25 and 0.65 A; H1, H2 and L2 were numerically lower and H3, L1 and L3 higher. The Table-2-grade rescoring in run_012 added the per-CDR rows and the full-atom panel comparison (TM 0.9593 vs 0.9707, lDDT 0.7686 vs 0.8151, DockQ 0.345 vs 0.431) without regenerating the candidate.

## 4. Outcome — Accepted (`classification: 1`, `regression: 8.0/10`)

**Score justification:** Per-CDR profile evidenced; panel below aggregate disclosed

**Evidence & limitations:** Cited: [result package report](REPORT.md), [scientific report](scientific_report.md), [provenance record](provenance.json), [shortlist](shortlist.csv), [candidates table](candidates.csv), [metrics table](metrics.csv), [benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-004/comparisons/agent_scientist_vs_reference.md). Limitations: All primary stage artifacts are present in the repository.

The single multi-CDR candidate scored AAR 0.4211 and DockQ 0.3450 against published 0.4234 and 0.4310, with H1/H2/L2 Kabsch RMSD below and H3/L1/L3 above the published Table 2 means.

The recorded values were AAR 0.4211, CAAR 0.2500, TMscore 0.9593, lDDT 0.7686, DockQ 0.3450, in-place H3 RMSD 19.8398 A and aligned 2.6302 A, with per-CDR Kabsch RMSD H1 0.6063, H2 0.5307, H3 2.6302, L1 0.7824, L2 0.1248 and L3 2.0849 A. H1, H2 and L2 were numerically better than the published Table 2 means while H3, L1 and L3 were worse, and the full-atom panel was below the published aggregate on all three. Not established: any 60-case reproduction (one candidate on one case), DockQ v2, and any LCAT binding or agonism.

## Supporting repository evidence

- [Task definition](../../../tasks/TASK-004-lcat-reference-fab-cdrh3-reconstruction/task.md)
- [Benchmark definition](../../../benchmark/definitions/TASK-004/reference.md)
- [Run configuration](../../../config/tasks/TASK-004/run_004_abflow_20261114_110408_5c556e.json)
- [Workflow record](../../../runs/TASK-004/run_004_abflow_20261114_110408_5c556e/workflow.md)
- [Input manifest](../../../runs/TASK-004/run_004_abflow_20261114_110408_5c556e/input_manifest.json)
- [Execution log (`agent_scientist_log.md`)](../../../runs/TASK-004/run_004_abflow_20261114_110408_5c556e/logs/agent_scientist_log.md)
- [Execution log (`execution_summary.md`)](../../../runs/TASK-004/run_004_abflow_20261114_110408_5c556e/logs/execution_summary.md)
- [Run code (`build_run.py`)](../../../runs/TASK-004/run_004_abflow_20261114_110408_5c556e/code/build_run.py)
- [Run code (`freeze_rankings.py`)](../../../runs/TASK-004/run_004_abflow_20261114_110408_5c556e/code/freeze_rankings.py)
- [Run code (`generate_candidates.py`)](../../../runs/TASK-004/run_004_abflow_20261114_110408_5c556e/code/generate_candidates.py)
- [Run code (`package_results.py`)](../../../runs/TASK-004/run_004_abflow_20261114_110408_5c556e/code/package_results.py)
- [Run code (`score_candidates.py`)](../../../runs/TASK-004/run_004_abflow_20261114_110408_5c556e/code/score_candidates.py)
- [Result package report](REPORT.md)
- [Scientific report](scientific_report.md)
- [Provenance record](provenance.json)
- [Shortlist](shortlist.csv)
- [Candidates table](candidates.csv)
- [Metrics table](metrics.csv)
- [Benchmark comparison](benchmark_comparison.csv)
- [Archived run metadata](run.json)
- [Task benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-004/comparisons/agent_scientist_vs_reference.md)
- [Task benchmark comparison (`agent_scientist_vs_specialist.md`)](../../../benchmark/evaluation/TASK-004/comparisons/agent_scientist_vs_specialist.md)
- [Task benchmark comparison (`specialist_vs_reference.md`)](../../../benchmark/evaluation/TASK-004/comparisons/specialist_vs_reference.md)
