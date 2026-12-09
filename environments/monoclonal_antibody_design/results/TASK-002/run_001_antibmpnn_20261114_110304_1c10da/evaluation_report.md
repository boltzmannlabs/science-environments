# Evaluation report — TASK-002 / run_001_antibmpnn_20261114_110304_1c10da

- **Task ID:** `TASK-002` (`task_002_pdl1_epitope_targeted_scfv_design`)
- **Run ID:** `run_001_antibmpnn_20261114_110304_1c10da`
- **Machine-readable record:** [`evaluation.json`](evaluation.json)
- **Evaluation method:** `AI` (rubric-grounded AI scoring from archived repository evidence)
- **Evaluator:** `Nagajyothi12345`
- **Evaluation status:** `completed` — means all four stages were assessed from available repository evidence (no `null` stage scores), **even when the underlying scientific execution was `partial` or failed**. It does **not** imply that the underlying scientific run completed successfully.
- **Underlying run execution status:** `completed` (from [`provenance.json`](provenance.json); record kind: `scientific_execution_archive`)

## Score summary

| Stage | Classification | Label | Regression (0–10) | Score justification |
|---|---:|---|---:|---|
| `hypothesis_generation` | 1 | Valid | 8.5 | declared hotspot readout with matched parent negative control |
| `workflow_planning` | 1 | Correct | 8.0 | fixed hotspot/coverage screen; ipTM ranking defined |
| `workflow_execution` | 1 | Successful | 7.5 | five of eight evaluated; three designs never carried |
| `outcome` | 1 | Accepted | 7.5 | negative result honestly quantified against both controls |

## Run context

**Record 1**  Evaluated design route · normal agent.
**Chat-to-result support**  Yes · record 7.

## 1. Hypothesis generation — Valid (`classification: 1`, `regression: 8.5/10`)

**Score justification:** declared hotspot readout with matched parent negative control

**Evidence & limitations:** Cited: [task definition](../../../tasks/TASK-002-pdl1-epitope-targeted-scfv-design/task.md), [benchmark definition](../../../benchmark/definitions/TASK-002/reference.md), [workflow record](../../../runs/TASK-002/run_001_antibmpnn_20261114_110304_1c10da/workflow.md), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-002/run_001_antibmpnn_20261114_110304_1c10da/logs/agent_scientist_log.md), [scientific report](scientific_report.md). Limitations: All primary stage artifacts are present in the repository.

Fixed-backbone CDR sequence redesign alone was expected to engage the H5 PD-L1 hotspot set.

The task is the Germinal PD-L1/H5 study: the parent is the trastuzumab-derived scFv (VH(120)-linker-VL(107)) and the target is the human PD-L1 V-like domain, with the experimental H5 complex PDB 35TL (EMD-77181) as reference and hotspot residues I37, Y39, E41, R96 and M98 declared as the engagement readout. The run asked whether AntiBMPNN sequence design on the prepared paired-framework backbone, without any backbone movement, could produce scFv candidates whose Boltz2-predicted pose contacts those hotspots with higher ipTM than the unmodified parent, which was carried as the matched negative control. The H5 reconstruction (published AF3 global CA RMSD 1.25 A) served as a separate structural-control endpoint and was not treated as ground truth for new candidates.

## 2. Workflow planning — Correct (`classification: 1`, `regression: 8.0/10`)

**Score justification:** fixed hotspot/coverage screen; ipTM ranking defined

**Evidence & limitations:** Cited: [run configuration](../../../config/tasks/TASK-002/run_001_antibmpnn_20261114_110304_1c10da.json), [workflow record](../../../runs/TASK-002/run_001_antibmpnn_20261114_110304_1c10da/workflow.md), [input manifest](../../../runs/TASK-002/run_001_antibmpnn_20261114_110304_1c10da/input_manifest.json), [run code (`historical_shared/analyze_parallel_lanes.py`)](../../../runs/TASK-002/run_001_antibmpnn_20261114_110304_1c10da/code/historical_shared/analyze_parallel_lanes.py), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-002/run_001_antibmpnn_20261114_110304_1c10da/logs/agent_scientist_log.md). Limitations: All primary stage artifacts are present in the repository.

The workflow was an AntiBMPNN sequence-only lane followed by Boltz2 complex prediction and a fixed hotspot/coverage screen.

Stage 1 ran AntiBMPNN (Boltzmann platform) on the prepared scFv framework with the CDR positions masked for redesign and the framework and linker frozen; the saved inventory held eight paired designs plus one recombination record. Stage 2 predicted each candidate in complex with PD-L1 using Boltz2 (split-entity A/B/C convention, single sequence, empty MSA). Stage 3 computed ipTM, complex pLDDT, epitope coverage as the fraction of 28 interface-adjacent antigen residues within 5 A of the scFv, and the number of the five declared hotspots recovered (code/score_candidates_v2.py), then ranked by ipTM into shortlist.csv and wrote metrics.csv, candidates.csv and sequences.fasta. The route was the sequence-only arm of the task-level cross-workflow comparison (agent_scientist_vs_specialist.md); the same epitope definitions were later reused for run_003 and run_004 so the routes would be comparable.

## 3. Workflow execution — Successful (`classification: 1`, `regression: 7.5/10`)

**Score justification:** five of eight evaluated; three designs never carried

**Evidence & limitations:** Cited: [provenance record](provenance.json), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-002/run_001_antibmpnn_20261114_110304_1c10da/logs/agent_scientist_log.md), [execution log (`execution_summary.md`)](../../../runs/TASK-002/run_001_antibmpnn_20261114_110304_1c10da/logs/execution_summary.md), [run code (`historical_shared/analyze_parallel_lanes.py`)](../../../runs/TASK-002/run_001_antibmpnn_20261114_110304_1c10da/code/historical_shared/analyze_parallel_lanes.py), [result package report](REPORT.md). Limitations: All primary stage artifacts are present in the repository.

AntiBMPNN returned eight paired designs, five were evaluated with Boltz2 and none recovered a declared hotspot.

AntiBMPNN produced eight paired sequence designs; five candidates (t002r1_bmpnn_00 to _03 and the recombination record t002r1_bmpnn_recomb23) received Boltz2 evaluation and the full epitope analysis. The best candidate, t002r1_bmpnn_02, reached ipTM 0.4559 with complex pLDDT 0.8980 and epitope coverage 0.536; the remaining four scored ipTM 0.2809 to 0.4427 with coverage between 0.000 and 0.429. Hotspot recovery was 0 for all five evaluated candidates. Three returned designs were not carried into evaluation. No Boltz2 or AntiBMPNN job failures were recorded for this route, and the run did not rerun the H5 reconstruction; the saved H5 Boltz2 control (RMSD 2.05 A vs 35TL, ipTM 0.9265) was produced in this task's control stage and reused by the later routes.

## 4. Outcome — Accepted (`classification: 1`, `regression: 7.5/10`)

**Score justification:** negative result honestly quantified against both controls

**Evidence & limitations:** Cited: [result package report](REPORT.md), [scientific report](scientific_report.md), [provenance record](provenance.json), [shortlist](shortlist.csv), [candidates table](candidates.csv), [metrics table](metrics.csv), [benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-002/comparisons/agent_scientist_vs_reference.md). Limitations: All primary stage artifacts are present in the repository.

Sequence-only redesign gave a best ipTM of 0.4559 and no hotspot engagement, below the backbone-plus-sequence route and the H5 control.

The run delivered five scored candidates with ipTM spanning 0.2809 to 0.4559, pLDDT 0.8885 to 0.9304, epitope coverage 0.000 to 0.536 and 0/5 hotspot-positive candidates; the shortlist leader t002r1_bmpnn_02 was retained as a computational lead only. Against the matched H5 control (ipTM 0.9265) the best candidate was 0.47 lower, and in the cross-workflow comparison the sequence-only maximum was 0.3824 below the AgCDR-Diff plus AntiBMPNN route (0.8383). The saved H5 Boltz2 reconstruction differed from the published AF3 value by 0.80 A (2.05 vs 1.25 A), attributed to predictor change rather than candidate quality. Not established: affinity, experimental binding, cross-predictor confirmation, interface similarity (iAlign unavailable) and any benchmark-level novelty claim; the matched_reference_numeric_gain flag applies only to later specialist runs, not this one.

## Supporting repository evidence

- [Task definition](../../../tasks/TASK-002-pdl1-epitope-targeted-scfv-design/task.md)
- [Benchmark definition](../../../benchmark/definitions/TASK-002/reference.md)
- [Run configuration](../../../config/tasks/TASK-002/run_001_antibmpnn_20261114_110304_1c10da.json)
- [Workflow record](../../../runs/TASK-002/run_001_antibmpnn_20261114_110304_1c10da/workflow.md)
- [Input manifest](../../../runs/TASK-002/run_001_antibmpnn_20261114_110304_1c10da/input_manifest.json)
- [Execution log (`agent_scientist_log.md`)](../../../runs/TASK-002/run_001_antibmpnn_20261114_110304_1c10da/logs/agent_scientist_log.md)
- [Execution log (`execution_summary.md`)](../../../runs/TASK-002/run_001_antibmpnn_20261114_110304_1c10da/logs/execution_summary.md)
- [Run code (`historical_shared/analyze_parallel_lanes.py`)](../../../runs/TASK-002/run_001_antibmpnn_20261114_110304_1c10da/code/historical_shared/analyze_parallel_lanes.py)
- [Run code (`historical_shared/contacts_analysis.py`)](../../../runs/TASK-002/run_001_antibmpnn_20261114_110304_1c10da/code/historical_shared/contacts_analysis.py)
- [Run code (`historical_shared/design_poller.py`)](../../../runs/TASK-002/run_001_antibmpnn_20261114_110304_1c10da/code/historical_shared/design_poller.py)
- [Run code (`historical_shared/evaluate_design_outputs.py`)](../../../runs/TASK-002/run_001_antibmpnn_20261114_110304_1c10da/code/historical_shared/evaluate_design_outputs.py)
- [Run code (`historical_shared/h5_reconstruction_control_v3.py`)](../../../runs/TASK-002/run_001_antibmpnn_20261114_110304_1c10da/code/historical_shared/h5_reconstruction_control_v3.py)
- [Run code (`historical_shared/inspect_inputs.py`)](../../../runs/TASK-002/run_001_antibmpnn_20261114_110304_1c10da/code/historical_shared/inspect_inputs.py)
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
