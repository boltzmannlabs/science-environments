# Evaluation report — TASK-002 / run_003_agcdr_antibmpnn_20261114_110304_1c10da

- **Task ID:** `TASK-002` (`task_002_pdl1_epitope_targeted_scfv_design`)
- **Run ID:** `run_003_agcdr_antibmpnn_20261114_110304_1c10da`
- **Machine-readable record:** [`evaluation.json`](evaluation.json)
- **Evaluation method:** `AI` (rubric-grounded AI scoring from archived repository evidence)
- **Evaluator:** `Nagajyothi12345`
- **Evaluation status:** `completed` — means all four stages were assessed from available repository evidence (no `null` stage scores), **even when the underlying scientific execution was `partial` or failed**. It does **not** imply that the underlying scientific run completed successfully.
- **Underlying run execution status:** `completed` (from [`provenance.json`](provenance.json); record kind: `scientific_execution_archive`)

## Score summary

| Stage | Classification | Label | Regression (0–10) | Score justification |
|---|---:|---|---:|---|
| `hypothesis_generation` | 1 | Valid | 8.5 | explicit comparators: run_001 best and H5 control |
| `workflow_planning` | 1 | Correct | 8.0 | shared evaluation convention for cross-route comparability |
| `workflow_execution` | 1 | Successful | 8.5 | all eight evaluated, no failures, pose saved |
| `outcome` | 1 | Accepted | 8.5 | 0.3824 gain matched evidence; H5 control unmet |

## Run context

**Record 3**  Evaluated design route · normal agent.
**Chat-to-result support**  Yes · record 7.

## 1. Hypothesis generation — Valid (`classification: 1`, `regression: 8.5/10`)

**Score justification:** explicit comparators: run_001 best and H5 control

**Evidence & limitations:** Cited: [task definition](../../../tasks/TASK-002-pdl1-epitope-targeted-scfv-design/task.md), [benchmark definition](../../../benchmark/definitions/TASK-002/reference.md), [workflow record](../../../runs/TASK-002/run_003_agcdr_antibmpnn_20261114_110304_1c10da/workflow.md), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-002/run_003_agcdr_antibmpnn_20261114_110304_1c10da/logs/agent_scientist_log.md), [scientific report](scientific_report.md). Limitations: All primary stage artifacts are present in the repository.

Diversifying the CDR backbone with AgCDR-Diff before AntiBMPNN was expected to recover the PD-L1 hotspot pattern that sequence-only design missed.

The hypothesis was that the fixed parent backbone was the limiting factor in run_001, so AgCDR-Diff would first generate diversified CDR backbones on the placed PD-L1 complex and AntiBMPNN would then design sequences on them, with the same Boltz2 evaluation, 28-residue epitope coverage fraction and five-hotspot readout (I37, Y39, E41, R96, M98) as the sequence-only lane. The comparator was run_001's best ipTM 0.4559 and zero hotspot recovery, and the structural reference remained the H5 complex PDB 35TL with the saved Boltz2 H5 reconstruction as control. The pose donor for the placed complex was the 5X8M durvalumab pose, with H5 coordinates excluded from generation.

## 2. Workflow planning — Correct (`classification: 1`, `regression: 8.0/10`)

**Score justification:** shared evaluation convention for cross-route comparability

**Evidence & limitations:** Cited: [run configuration](../../../config/tasks/TASK-002/run_003_agcdr_antibmpnn_20261114_110304_1c10da.json), [workflow record](../../../runs/TASK-002/run_003_agcdr_antibmpnn_20261114_110304_1c10da/workflow.md), [input manifest](../../../runs/TASK-002/run_003_agcdr_antibmpnn_20261114_110304_1c10da/input_manifest.json), [run code (`historical_shared/analyze_parallel_lanes.py`)](../../../runs/TASK-002/run_003_agcdr_antibmpnn_20261114_110304_1c10da/code/historical_shared/analyze_parallel_lanes.py), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-002/run_003_agcdr_antibmpnn_20261114_110304_1c10da/logs/agent_scientist_log.md). Limitations: All primary stage artifacts are present in the repository.

The workflow chained AgCDR-Diff backbone diversification into AntiBMPNN sequence design, then applied the shared Boltz2 hotspot screen.

Stage 1 ran AgCDR-Diff on the prepared antibody-antigen complex to resample the CDR backbones while holding the framework. Stage 2 ran AntiBMPNN on each diversified backbone to design the CDR sequences. Stage 3 predicted every candidate in complex with PD-L1 using Boltz2 under the same split-entity convention as run_001 and computed ipTM, complex pLDDT, epitope coverage and hotspot recovery; the eight candidates were ranked by ipTM into shortlist.csv with metrics.csv, candidates.csv, sequences.fasta and structures/. The route was designated the backbone-plus-sequence arm of the task-level comparison (comparison.md) and its placed complex was later reused as the pose anchor for the DiffAb codesign run.

## 3. Workflow execution — Successful (`classification: 1`, `regression: 8.5/10`)

**Score justification:** all eight evaluated, no failures, pose saved

**Evidence & limitations:** Cited: [provenance record](provenance.json), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-002/run_003_agcdr_antibmpnn_20261114_110304_1c10da/logs/agent_scientist_log.md), [execution log (`execution_summary.md`)](../../../runs/TASK-002/run_003_agcdr_antibmpnn_20261114_110304_1c10da/logs/execution_summary.md), [run code (`historical_shared/analyze_parallel_lanes.py`)](../../../runs/TASK-002/run_003_agcdr_antibmpnn_20261114_110304_1c10da/code/historical_shared/analyze_parallel_lanes.py), [result package report](REPORT.md). Limitations: All primary stage artifacts are present in the repository.

AgCDR-Diff plus AntiBMPNN produced eight evaluated candidates with a best ipTM of 0.8383 and five hotspot-positive designs.

The lane returned eight candidates (t002r1_agcdr1_c0 to c7), all eight were evaluated with Boltz2, and the results were ipTM 0.3669 to 0.8383 with pLDDT 0.8516 to 0.9083. The leader t002r1_agcdr1_c5 reached ipTM 0.8383, pLDDT 0.8705, epitope coverage 0.500 and two hotspots (A41 and A98); t002r1_agcdr1_c2 followed at ipTM 0.7458 with one hotspot. Five of eight candidates recovered at least one declared hotspot and epitope coverage spanned 0.357 to 0.607. No job failure was recorded in this lane; the placed complex from this run (antigen CA RMSD 0.559, framework RMSD 0.401 vs the 5X8M pose donor) was saved and reused.

## 4. Outcome — Accepted (`classification: 1`, `regression: 8.5/10`)

**Score justification:** 0.3824 gain matched evidence; H5 control unmet

**Evidence & limitations:** Cited: [result package report](REPORT.md), [scientific report](scientific_report.md), [provenance record](provenance.json), [shortlist](shortlist.csv), [candidates table](candidates.csv), [metrics table](metrics.csv), [benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-002/comparisons/agent_scientist_vs_reference.md). Limitations: All primary stage artifacts are present in the repository.

Backbone diversification raised the best ipTM by 0.3824 over sequence-only and produced 5/8 hotspot-positive candidates, still below the H5 control.

The route delivered eight scored candidates with ipTM 0.3669 to 0.8383 and 5/8 hotspot-positive, improving the candidate ipTM maximum by 0.3824 over run_001 (0.8383 vs 0.4559) and making t002r1_agcdr1_c5 the strongest normal-agent candidate in the task. Epitope coverage ranged 0.357 to 0.607 and no candidate reached the H5 control ipTM of 0.9265. The saved H5 Boltz2 reconstruction remained 0.80 A above the published AF3 RMSD (2.05 vs 1.25 A). Not established: affinity or experimental validation, interface similarity (not computed), CDR identity against the study's database-wide novelty (not computed), and cross-predictor confirmation, which was only added by the later specialist runs.

## Supporting repository evidence

- [Task definition](../../../tasks/TASK-002-pdl1-epitope-targeted-scfv-design/task.md)
- [Benchmark definition](../../../benchmark/definitions/TASK-002/reference.md)
- [Run configuration](../../../config/tasks/TASK-002/run_003_agcdr_antibmpnn_20261114_110304_1c10da.json)
- [Workflow record](../../../runs/TASK-002/run_003_agcdr_antibmpnn_20261114_110304_1c10da/workflow.md)
- [Input manifest](../../../runs/TASK-002/run_003_agcdr_antibmpnn_20261114_110304_1c10da/input_manifest.json)
- [Execution log (`agent_scientist_log.md`)](../../../runs/TASK-002/run_003_agcdr_antibmpnn_20261114_110304_1c10da/logs/agent_scientist_log.md)
- [Execution log (`execution_summary.md`)](../../../runs/TASK-002/run_003_agcdr_antibmpnn_20261114_110304_1c10da/logs/execution_summary.md)
- [Run code (`historical_shared/analyze_parallel_lanes.py`)](../../../runs/TASK-002/run_003_agcdr_antibmpnn_20261114_110304_1c10da/code/historical_shared/analyze_parallel_lanes.py)
- [Run code (`historical_shared/contacts_analysis.py`)](../../../runs/TASK-002/run_003_agcdr_antibmpnn_20261114_110304_1c10da/code/historical_shared/contacts_analysis.py)
- [Run code (`historical_shared/design_poller.py`)](../../../runs/TASK-002/run_003_agcdr_antibmpnn_20261114_110304_1c10da/code/historical_shared/design_poller.py)
- [Run code (`historical_shared/evaluate_design_outputs.py`)](../../../runs/TASK-002/run_003_agcdr_antibmpnn_20261114_110304_1c10da/code/historical_shared/evaluate_design_outputs.py)
- [Run code (`historical_shared/h5_reconstruction_control_v3.py`)](../../../runs/TASK-002/run_003_agcdr_antibmpnn_20261114_110304_1c10da/code/historical_shared/h5_reconstruction_control_v3.py)
- [Run code (`historical_shared/inspect_inputs.py`)](../../../runs/TASK-002/run_003_agcdr_antibmpnn_20261114_110304_1c10da/code/historical_shared/inspect_inputs.py)
- [Result package report](REPORT.md)
- [Scientific report](scientific_report.md)
- [Provenance record](provenance.json)
- [Shortlist](shortlist.csv)
- [Candidates table](candidates.csv)
- [Metrics table](metrics.csv)
- [Benchmark comparison](benchmark_comparison.csv)
- [Archived run metadata](run.json)
- [Task benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-002/comparisons/agent_scientist_vs_reference.md)
- [Task benchmark comparison (`agent_scientist_vs_specialist.md`)](../../../benchmark/evaluation/TASK-002/comparisons/agent_scientist_vs_specialist.md)
- [Task benchmark comparison (`specialist_vs_reference.md`)](../../../benchmark/evaluation/TASK-002/comparisons/specialist_vs_reference.md)
