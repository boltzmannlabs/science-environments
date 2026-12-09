# Evaluation report — TASK-004 / run_001_abflow_20261114_110408_5c556e

- **Task ID:** `TASK-004` (`task_004_lcat_reference_fab_cdrh3_reconstruction`)
- **Run ID:** `run_001_abflow_20261114_110408_5c556e`
- **Machine-readable record:** [`evaluation.json`](evaluation.json)
- **Evaluation method:** `AI` (rubric-grounded AI scoring from archived repository evidence)
- **Evaluator:** `Nagajyothi12345`
- **Evaluation status:** `completed` — means all four stages were assessed from available repository evidence (no `null` stage scores), **even when the underlying scientific execution was `partial` or failed**. It does **not** imply that the underlying scientific run completed successfully.
- **Underlying run execution status:** `completed` (from [`provenance.json`](provenance.json); record kind: `scientific_execution_archive`)

## Score summary

| Stage | Classification | Label | Regression (0–10) | Score justification |
|---|---:|---|---:|---|
| `hypothesis_generation` | 1 | Valid | 9.0 | Pre-specified metric set against published aggregate and cross-run comparators |
| `workflow_planning` | 1 | Correct | 8.5 | Freeze-before-evaluate ordering; native unsealed only after freeze |
| `workflow_execution` | 1 | Successful | 8.0 | 33 structures, identities and length verified, full metric set computed |
| `outcome` | 1 | Accepted | 8.0 | Single-case values evidenced; single versus aggregate framing kept separate |

## Run context

**Record 1**  Completed pose-blind route · normal agent.
**Chat-to-result support**  Yes · record 11.

## 1. Hypothesis generation — Valid (`classification: 1`, `regression: 9.0/10`)

**Score justification:** Pre-specified metric set against published aggregate and cross-run comparators

**Evidence & limitations:** Cited: [task definition](../../../tasks/TASK-004-lcat-reference-fab-cdrh3-reconstruction/task.md), [benchmark definition](../../../benchmark/definitions/TASK-004/reference.md), [workflow record](../../../runs/TASK-004/run_001_abflow_20261114_110408_5c556e/workflow.md), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-004/run_001_abflow_20261114_110408_5c556e/logs/agent_scientist_log.md), [scientific report](scientific_report.md). Limitations: All primary stage artifacts are present in the repository.

AbFlow's released paratope-centric H3 model was expected to reconstruct the native 19-residue CDR-H3 of the LCAT crystallization Fab 5BV7 from a pose-blind masked input.

The task reconstructs CDR-H3 of the 5BV7 Fab1 (heavy chain C, light chain B; the crystallization tool, not the agonistic mAb 27C3) with the H3 loop masked at chain C IMGT 105-117 including insertion codes (19 residues). The hypothesis was that AbFlow's paratope_centric_design checkpoint, given the masked structure without the native H3 or its pose, would generate H3 sequences and backbones whose sequence recovery (AAR/CAAR), in-place and Kabsch-aligned CDR-H3 RMSD, TMscore, lDDT and DockQ approach the published 60-case AbFlow aggregate (AAR 0.4234, DockQ 0.423/0.431). The comparators were the published Table 1 and Table 2 means and the run_002 to run_004 tracks under the task's cross-run comparison; the deliverable was candidates.csv, shortlist.csv, sequences.fasta, structures and metrics scored with the authors' evaluator.

## 2. Workflow planning — Correct (`classification: 1`, `regression: 8.5/10`)

**Score justification:** Freeze-before-evaluate ordering; native unsealed only after freeze

**Evidence & limitations:** Cited: [run configuration](../../../config/tasks/TASK-004/run_001_abflow_20261114_110408_5c556e.json), [workflow record](../../../runs/TASK-004/run_001_abflow_20261114_110408_5c556e/workflow.md), [input manifest](../../../runs/TASK-004/run_001_abflow_20261114_110408_5c556e/input_manifest.json), [run code (`build_run.py`)](../../../runs/TASK-004/run_001_abflow_20261114_110408_5c556e/code/build_run.py), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-004/run_001_abflow_20261114_110408_5c556e/logs/agent_scientist_log.md). Limitations: All primary stage artifacts are present in the repository.

The workflow was AbFlow pose-blind H3 generation, a frozen model-score ranking, and matched evaluation with the authors' evaluator against the held-out native H3.

Stage 1 prepared the masked 5BV7 input (coordinates removed for the 19-residue H3 window, chain mapping and L4F/N5D verified by a 10/10 gate). Stage 2 ran AbFlow locally with the paratope-centric checkpoint in pose-blind mode: one single-sample result plus a separate 32-draw pool, giving 33 structures that all retained the declared framework and light-chain identities and the 19-residue H3 length. Stage 3 froze candidate ordering from the recorded model ranking before any evaluation (single sample 5bv7_h3_000, pool 5bv7_h3_015). Stage 4 applied the authors' evaluator (cal_metrics.py: AAR, CAAR, TMscore, structural lDDT, in-place and Kabsch H3 RMSD, DockQ) with the native H3 unsealed only after the freeze, and wrote metrics.csv, candidates.csv, shortlist.csv and the cross-run comparison.

## 3. Workflow execution — Successful (`classification: 1`, `regression: 8.0/10`)

**Score justification:** 33 structures, identities and length verified, full metric set computed

**Evidence & limitations:** Cited: [provenance record](provenance.json), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-004/run_001_abflow_20261114_110408_5c556e/logs/agent_scientist_log.md), [execution log (`execution_summary.md`)](../../../runs/TASK-004/run_001_abflow_20261114_110408_5c556e/logs/execution_summary.md), [run code (`build_run.py`)](../../../runs/TASK-004/run_001_abflow_20261114_110408_5c556e/code/build_run.py), [result package report](REPORT.md). Limitations: All primary stage artifacts are present in the repository.

AbFlow generated 33 structures (1 single sample plus a 32-draw pool), all retained the 19-residue H3 length, and the frozen single sample scored AAR 0.5263 and DockQ 0.8890.

The single-sample run produced 5bv7_h3_000 with AAR 0.5263, CAAR 0.3333, TMscore 0.9648, lDDT 0.8105, in-place H3 RMSD 14.472 A, Kabsch-aligned H3 RMSD 2.0418 A and DockQ 0.8890; the 32-pool means were AAR 0.5263, CAAR 0.3333, TMscore 0.9653, lDDT 0.8104, RMSD 14.5787/1.9862 A and DockQ 0.8611, with 5bv7_h3_015 frozen first in the pool. The task-level bundle later carried 8 AbFlow structures (34 raw draws reduced to 5 unique in the later specialist re-verification). The 60-case AbFlow benchmark itself was reproduced in run_011's environment (AAR 0.420873, DockQ 0.423950), so this run's single-case values sit against a locally reproduced aggregate as well as the published one.

## 4. Outcome — Accepted (`classification: 1`, `regression: 8.0/10`)

**Score justification:** Single-case values evidenced; single versus aggregate framing kept separate

**Evidence & limitations:** Cited: [result package report](REPORT.md), [scientific report](scientific_report.md), [provenance record](provenance.json), [shortlist](shortlist.csv), [candidates table](candidates.csv), [metrics table](metrics.csv), [benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-004/comparisons/agent_scientist_vs_reference.md). Limitations: All primary stage artifacts are present in the repository.

The frozen single sample reached AAR 0.5263 and DockQ 0.8890 against published 60-case means of 0.4234 and 0.423, with H3 Kabsch RMSD 2.04 A versus the published 1.83 A.

The recorded single-sample endpoints were AAR 0.5263, CAAR 0.3333, TMscore 0.9648, lDDT 0.8105, in-place H3 RMSD 14.472 A, aligned H3 RMSD 2.0418 A and DockQ 0.8890; the pool mean DockQ was 0.8611. Against the published 60-case aggregates (AAR 0.4234, CAAR 0.2824, TM 0.9736, lDDT 0.8522, DockQ 0.423) the single-case AAR and DockQ are numerically higher while TM and lDDT are lower, and the report keeps single-sample and pool scopes separate. Not established: any 60-case reproduction from this run (one 5BV7 case only), DockQ v2, and any LCAT binding or agonism, since reconstruction accuracy does not establish function.

## Supporting repository evidence

- [Task definition](../../../tasks/TASK-004-lcat-reference-fab-cdrh3-reconstruction/task.md)
- [Benchmark definition](../../../benchmark/definitions/TASK-004/reference.md)
- [Run configuration](../../../config/tasks/TASK-004/run_001_abflow_20261114_110408_5c556e.json)
- [Workflow record](../../../runs/TASK-004/run_001_abflow_20261114_110408_5c556e/workflow.md)
- [Input manifest](../../../runs/TASK-004/run_001_abflow_20261114_110408_5c556e/input_manifest.json)
- [Execution log (`agent_scientist_log.md`)](../../../runs/TASK-004/run_001_abflow_20261114_110408_5c556e/logs/agent_scientist_log.md)
- [Execution log (`execution_summary.md`)](../../../runs/TASK-004/run_001_abflow_20261114_110408_5c556e/logs/execution_summary.md)
- [Run code (`build_run.py`)](../../../runs/TASK-004/run_001_abflow_20261114_110408_5c556e/code/build_run.py)
- [Run code (`freeze_rankings.py`)](../../../runs/TASK-004/run_001_abflow_20261114_110408_5c556e/code/freeze_rankings.py)
- [Run code (`generate_candidates.py`)](../../../runs/TASK-004/run_001_abflow_20261114_110408_5c556e/code/generate_candidates.py)
- [Run code (`package_results.py`)](../../../runs/TASK-004/run_001_abflow_20261114_110408_5c556e/code/package_results.py)
- [Run code (`score_candidates.py`)](../../../runs/TASK-004/run_001_abflow_20261114_110408_5c556e/code/score_candidates.py)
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
