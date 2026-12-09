# Evaluation report — TASK-002 / run_002_rfantibody_20261114_110304_1c10da

- **Task ID:** `TASK-002` (`task_002_pdl1_epitope_targeted_scfv_design`)
- **Run ID:** `run_002_rfantibody_20261114_110304_1c10da`
- **Machine-readable record:** [`evaluation.json`](evaluation.json)
- **Evaluation method:** `AI` (rubric-grounded AI scoring from archived repository evidence)
- **Evaluator:** `Nagajyothi12345`
- **Evaluation status:** `completed` — means all four stages were assessed from available repository evidence (no `null` stage scores), **even when the underlying scientific execution was `partial` or failed**. It does **not** imply that the underlying scientific run completed successfully.
- **Underlying run execution status:** `completed` (from [`provenance.json`](provenance.json); record kind: `scientific_execution_archive`)

## Score summary

| Stage | Classification | Label | Regression (0–10) | Score justification |
|---|---:|---|---:|---|
| `hypothesis_generation` | 1 | Valid | 8.0 | paired-format eligibility question with declared comparator |
| `workflow_planning` | 1 | Correct | 8.0 | format gate with empty-shortlist fallback pre-defined |
| `workflow_execution` | 1 | Successful | 8.0 | 16 returned, 0 eligible, full library retained |
| `outcome` | 1 | Accepted | 7.5 | negative eligibility result honestly scoped |

## Run context

**Record 2**  Completed format screen · normal agent.
**Chat-to-result support**  Yes · record 7.

## 1. Hypothesis generation — Valid (`classification: 1`, `regression: 8.0/10`)

**Score justification:** paired-format eligibility question with declared comparator

**Evidence & limitations:** Cited: [task definition](../../../tasks/TASK-002-pdl1-epitope-targeted-scfv-design/task.md), [benchmark definition](../../../benchmark/definitions/TASK-002/reference.md), [workflow record](../../../runs/TASK-002/run_002_rfantibody_20261114_110304_1c10da/workflow.md), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-002/run_002_rfantibody_20261114_110304_1c10da/logs/agent_scientist_log.md), [scientific report](scientific_report.md). Limitations: All primary stage artifacts are present in the repository.

RF-Antibody de novo generation was expected to return paired VH/VL scFv candidates for the PD-L1 epitope task.

Within the Germinal PD-L1/H5 task, this lane asked whether RF-Antibody (rfdiffusion_proteinmpnn) conditioned on the PD-L1 V-like domain and the trastuzumab-derived parent framework would return designs that satisfy the task's paired VH/VL scFv contract, with the same hotspot set (I37, Y39, E41, R96, M98) and PDB 35TL reference as the comparator. The expected deliverable was a sequence library whose chain format could be screened for eligibility before any Boltz2 evaluation; the hypothesis under test was that RF-Antibody would supply a different backbone family from AntiBMPNN and so broaden the candidate pool rather than improve any single score.

## 2. Workflow planning — Correct (`classification: 1`, `regression: 8.0/10`)

**Score justification:** format gate with empty-shortlist fallback pre-defined

**Evidence & limitations:** Cited: [run configuration](../../../config/tasks/TASK-002/run_002_rfantibody_20261114_110304_1c10da.json), [workflow record](../../../runs/TASK-002/run_002_rfantibody_20261114_110304_1c10da/workflow.md), [input manifest](../../../runs/TASK-002/run_002_rfantibody_20261114_110304_1c10da/input_manifest.json), [run code (`historical_shared/analyze_parallel_lanes.py`)](../../../runs/TASK-002/run_002_rfantibody_20261114_110304_1c10da/code/historical_shared/analyze_parallel_lanes.py), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-002/run_002_rfantibody_20261114_110304_1c10da/logs/agent_scientist_log.md). Limitations: All primary stage artifacts are present in the repository.

The workflow was an RF-Antibody generation step followed by a chain-format eligibility screen against the paired-antibody contract.

Stage 1 ran RF-Antibody on the prepared PD-L1 target with the framework context, requesting de novo binders. Stage 2 applied the task's sequence-format gate: each returned record had to contain a paired VH and VL compatible with the scFv construct before it could enter Boltz2 prediction. Stage 3 recorded the complete returned library in the native sequence tables, the group-level eligibility verdict in candidates.csv, and an empty shortlist.csv if no record passed; structures/ and run.json captured tool parameters. The route was planned as one of four designed workflows in the task's planning table (W1 to W4) and was the first executed so that its eligibility result could decide whether the epitope-conditioned epitope_abgen lane was needed.

## 3. Workflow execution — Successful (`classification: 1`, `regression: 8.0/10`)

**Score justification:** 16 returned, 0 eligible, full library retained

**Evidence & limitations:** Cited: [provenance record](provenance.json), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-002/run_002_rfantibody_20261114_110304_1c10da/logs/agent_scientist_log.md), [execution log (`execution_summary.md`)](../../../runs/TASK-002/run_002_rfantibody_20261114_110304_1c10da/logs/execution_summary.md), [run code (`historical_shared/analyze_parallel_lanes.py`)](../../../runs/TASK-002/run_002_rfantibody_20261114_110304_1c10da/code/historical_shared/analyze_parallel_lanes.py), [result package report](REPORT.md). Limitations: All primary stage artifacts are present in the repository.

RF-Antibody returned 16 VH-only designs and the eligibility screen admitted zero paired candidates.

RF-Antibody returned 16 designs, all VH-only; the sequence-format assessment recorded 16 returned rows and 0 paired-eligible candidates against the VH/VL requirement, so no Boltz2 complex prediction was run for this route and shortlist.csv stayed empty. The native sequence tables retained the full 16-row library and the candidate inventory recorded the group-level eligibility result. One RF-Antibody row was later carried into the task-level candidate inventory as the excluded contrast. Because the route produced no evaluable candidate, the planning table recorded its outcome as a completed generation with a negative eligibility result rather than a failure, and the task moved to the AgCDR-Diff plus AntiBMPNN lane.

## 4. Outcome — Accepted (`classification: 1`, `regression: 7.5/10`)

**Score justification:** negative eligibility result honestly scoped

**Evidence & limitations:** Cited: [result package report](REPORT.md), [scientific report](scientific_report.md), [provenance record](provenance.json), [shortlist](shortlist.csv), [candidates table](candidates.csv), [benchmark comparison](benchmark_comparison.csv), [benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-002/comparisons/agent_scientist_vs_reference.md). Limitations: All primary stage artifacts are present in the repository.

The route closed with 16 VH-only returns, 0 paired-eligible candidates and no scored complex.

The recorded outcome was 16 returned VH-only designs and 0 paired-eligible candidates, so the route contributed a generation and format-screening result to the cross-workflow PD-L1 comparison but no ipTM, pLDDT, coverage or hotspot numbers. No Boltz2 jobs were submitted and no candidate entered the shortlist. The eligibility failure is specific to the paired VH/VL scFv contract and does not establish that RF-Antibody cannot bind PD-L1; it establishes that the returned chain format was incompatible with the task's construct. Not established: any structural confidence, hotspot engagement, affinity or novelty for RF-Antibody under this contract, and no controlled comparison against the other routes was possible.

## Supporting repository evidence

- [Task definition](../../../tasks/TASK-002-pdl1-epitope-targeted-scfv-design/task.md)
- [Benchmark definition](../../../benchmark/definitions/TASK-002/reference.md)
- [Run configuration](../../../config/tasks/TASK-002/run_002_rfantibody_20261114_110304_1c10da.json)
- [Workflow record](../../../runs/TASK-002/run_002_rfantibody_20261114_110304_1c10da/workflow.md)
- [Input manifest](../../../runs/TASK-002/run_002_rfantibody_20261114_110304_1c10da/input_manifest.json)
- [Execution log (`agent_scientist_log.md`)](../../../runs/TASK-002/run_002_rfantibody_20261114_110304_1c10da/logs/agent_scientist_log.md)
- [Execution log (`execution_summary.md`)](../../../runs/TASK-002/run_002_rfantibody_20261114_110304_1c10da/logs/execution_summary.md)
- [Run code (`historical_shared/analyze_parallel_lanes.py`)](../../../runs/TASK-002/run_002_rfantibody_20261114_110304_1c10da/code/historical_shared/analyze_parallel_lanes.py)
- [Run code (`historical_shared/contacts_analysis.py`)](../../../runs/TASK-002/run_002_rfantibody_20261114_110304_1c10da/code/historical_shared/contacts_analysis.py)
- [Run code (`historical_shared/design_poller.py`)](../../../runs/TASK-002/run_002_rfantibody_20261114_110304_1c10da/code/historical_shared/design_poller.py)
- [Run code (`historical_shared/evaluate_design_outputs.py`)](../../../runs/TASK-002/run_002_rfantibody_20261114_110304_1c10da/code/historical_shared/evaluate_design_outputs.py)
- [Run code (`historical_shared/h5_reconstruction_control_v3.py`)](../../../runs/TASK-002/run_002_rfantibody_20261114_110304_1c10da/code/historical_shared/h5_reconstruction_control_v3.py)
- [Run code (`historical_shared/inspect_inputs.py`)](../../../runs/TASK-002/run_002_rfantibody_20261114_110304_1c10da/code/historical_shared/inspect_inputs.py)
- [Result package report](REPORT.md)
- [Scientific report](scientific_report.md)
- [Provenance record](provenance.json)
- [Shortlist](shortlist.csv)
- [Candidates table](candidates.csv)
- [Benchmark comparison](benchmark_comparison.csv)
- [Archived run metadata](run.json)
- [Task benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-002/comparisons/agent_scientist_vs_reference.md)
- [Task benchmark comparison (`agent_scientist_vs_specialist.md`)](../../../benchmark/evaluation/TASK-002/comparisons/agent_scientist_vs_specialist.md)
- [Task benchmark comparison (`specialist_vs_reference.md`)](../../../benchmark/evaluation/TASK-002/comparisons/specialist_vs_reference.md)
