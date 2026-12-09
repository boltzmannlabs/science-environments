# Evaluation report — TASK-002 / run_005_diffab_boltz2_20261123_115030_1fa275

- **Task ID:** `TASK-002` (`task_002_pdl1_epitope_targeted_scfv_design`)
- **Run ID:** `run_005_diffab_boltz2_20261123_115030_1fa275`
- **Machine-readable record:** [`evaluation.json`](evaluation.json)
- **Evaluation method:** `AI` (rubric-grounded AI scoring from archived repository evidence)
- **Evaluator:** `Nagajyothi12345`
- **Evaluation status:** `completed` — means all four stages were assessed from available repository evidence (no `null` stage scores), **even when the underlying scientific execution was `partial` or failed**. It does **not** imply that the underlying scientific run completed successfully.
- **Underlying run execution status:** `completed` (from [`provenance.json`](provenance.json); record kind: `scientific_execution_archive`)

## Score summary

| Stage | Classification | Label | Regression (0–10) | Score justification |
|---|---:|---|---:|---|
| `hypothesis_generation` | 1 | Valid | 8.5 | matched-gain question with named comparators |
| `workflow_planning` | 1 | Correct | 8.5 | packaging with comparability limits, no rerun, lineage kept |
| `workflow_execution` | 1 | Successful | 8.5 | five files rebuilt from outputs; no upstream file modified |
| `outcome` | 1 | Accepted | 8.5 | parent-control gain recorded; non-controlled difference flagged |

## Run context

**Record 5**  Authoritative package for records 4 and 10 · specialist.
**Verified session**  `task2_subagent` · `20261123_115030_1fa275`.
**Chat-to-result support**  Yes · record 10.

## 1. Hypothesis generation — Valid (`classification: 1`, `regression: 8.5/10`)

**Score justification:** matched-gain question with named comparators

**Evidence & limitations:** Cited: [task definition](../../../tasks/TASK-002-pdl1-epitope-targeted-scfv-design/task.md), [benchmark definition](../../../benchmark/definitions/TASK-002/reference.md), [workflow record](../../../runs/TASK-002/run_005_diffab_boltz2_20261123_115030_1fa275/workflow.md), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-002/run_005_diffab_boltz2_20261123_115030_1fa275/logs/agent_scientist_log.md), [scientific report](scientific_report.md). Limitations: All primary stage artifacts are present in the repository.

The package recorded the specialist DiffAb codesign execution and tested whether it represented a gain over the earlier base runs and the parent control.

The package was created to give a repository run record for the specialist execution (native session 20261123_115030_1fa275) that produced run_004's DiffAb codesign result; its scientific question was whether the specialist record's best candidate ipTM 0.8796 constituted a matched gain over the earlier base runs (run_001 to run_003, best ipTM 0.8383) and the unmodified parent control (ipTM 0.6644) on the same PD-L1 hotspot set. The antigen, parent scFv, placed complex and H5 reference (35TL) were identical to run_004; the expected deliverable was a packaged candidates.csv, shortlist.csv, sequences.fasta, metrics.csv and benchmark_comparison.csv with a qualified base-versus-specialist interpretation rather than a new generation.

## 2. Workflow planning — Correct (`classification: 1`, `regression: 8.5/10`)

**Score justification:** packaging with comparability limits, no rerun, lineage kept

**Evidence & limitations:** Cited: [run configuration](../../../config/tasks/TASK-002/run_005_diffab_boltz2_20261123_115030_1fa275.json), [workflow record](../../../runs/TASK-002/run_005_diffab_boltz2_20261123_115030_1fa275/workflow.md), [input manifest](../../../runs/TASK-002/run_005_diffab_boltz2_20261123_115030_1fa275/input_manifest.json), [run code (`original/execution/rebuild_ledger_versioned.py`)](../../../runs/TASK-002/run_005_diffab_boltz2_20261123_115030_1fa275/code/original/execution/rebuild_ledger_versioned.py), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-002/run_005_diffab_boltz2_20261123_115030_1fa275/logs/agent_scientist_log.md). Limitations: All primary stage artifacts are present in the repository.

The packaging workflow reproduced run_004's inventory and added a base-versus-specialist record with explicit comparability limits.

The package retained the original report as raw/original_report.md, rebuilt candidates.csv from the saved selected/evaluated panel only (complete source pools stayed in raw artifacts), kept the original shortlist with eligibility following the source report, and wrote metrics.csv and benchmark_comparison.csv from the saved metrics.json. A base_vs_specialist.json compared the specialist best ipTM 0.8796 with the base best 0.8383, and matched_reference_finding.json recorded the parent-control comparison 0.6644 to 0.8796 for t002r4_diffab_11. No scientific job was submitted or rerun during packaging; the original run and ledger root were preserved in run.json under lineage with base_run_ids run_001, run_002 and run_003.

## 3. Workflow execution — Successful (`classification: 1`, `regression: 8.5/10`)

**Score justification:** five files rebuilt from outputs; no upstream file modified

**Evidence & limitations:** Cited: [provenance record](provenance.json), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-002/run_005_diffab_boltz2_20261123_115030_1fa275/logs/agent_scientist_log.md), [execution log (`execution_summary.md`)](../../../runs/TASK-002/run_005_diffab_boltz2_20261123_115030_1fa275/logs/execution_summary.md), [run code (`original/execution/rebuild_ledger_versioned.py`)](../../../runs/TASK-002/run_005_diffab_boltz2_20261123_115030_1fa275/code/original/execution/rebuild_ledger_versioned.py), [result package report](REPORT.md). Limitations: All primary stage artifacts are present in the repository.

Packaging copied the saved panel of 16 DiffAb candidates and computed the descriptive comparison without rerunning generation, prediction or evaluation.

The package wrote candidates.csv, shortlist.csv, sequences.fasta, metrics.csv and benchmark_comparison.csv from the existing run_004 outputs; the original report text was retained verbatim under the original numerical report section. The base-versus-specialist record computed the descriptive difference of 0.0413 in best ipTM (0.8796 vs 0.8383) and flagged that generation method, evaluation settings and epitope definitions differ. The matched reference finding recorded Boltz2 ipTM 0.6644 for the parent control and 0.8796 for t002r4_diffab_11 as a matched antibody/control comparison. Status was completed_with_reported_limitations; no sequence generation, model inference or accepted platform job was repeated, and no file in run_001 to run_003 or run_004 was modified.

## 4. Outcome — Accepted (`classification: 1`, `regression: 8.5/10`)

**Score justification:** parent-control gain recorded; non-controlled difference flagged

**Evidence & limitations:** Cited: [result package report](REPORT.md), [scientific report](scientific_report.md), [provenance record](provenance.json), [shortlist](shortlist.csv), [candidates table](candidates.csv), [metrics table](metrics.csv), [benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-002/comparisons/agent_scientist_vs_reference.md). Limitations: All primary stage artifacts are present in the repository.

The package established a matched parent-control gain of 0.6644 to 0.8796 ipTM and recorded the 0.0413 base-versus-specialist difference as non-controlled.

The packaged results were the run_004 values: best ipTM 0.8796 (t002r4_diffab_11, pLDDT 0.914), 7/16 candidates with 5/5 hotspots, 4/16 eligible under the frozen screen, and the parent control at 0.6644, giving a matched_reference_numeric_gain of 0.215 ipTM over the parent. The base-versus-specialist record stated 0.0413 as a descriptive difference with not_a_controlled_agent_comparison, because a controlled experiment with identical model, budget, inputs, scoring and independent repeats was not recorded. Not a win over the published H5 AF3 reconstruction (1.25 A) or the Germinal campaign aggregates (470 passing designs); interface similarity remained unavailable and no affinity or experimental validation was established.

## Supporting repository evidence

- [Task definition](../../../tasks/TASK-002-pdl1-epitope-targeted-scfv-design/task.md)
- [Benchmark definition](../../../benchmark/definitions/TASK-002/reference.md)
- [Run configuration](../../../config/tasks/TASK-002/run_005_diffab_boltz2_20261123_115030_1fa275.json)
- [Workflow record](../../../runs/TASK-002/run_005_diffab_boltz2_20261123_115030_1fa275/workflow.md)
- [Input manifest](../../../runs/TASK-002/run_005_diffab_boltz2_20261123_115030_1fa275/input_manifest.json)
- [Execution log (`agent_scientist_log.md`)](../../../runs/TASK-002/run_005_diffab_boltz2_20261123_115030_1fa275/logs/agent_scientist_log.md)
- [Execution log (`execution_summary.md`)](../../../runs/TASK-002/run_005_diffab_boltz2_20261123_115030_1fa275/logs/execution_summary.md)
- [Run code (`original/execution/rebuild_ledger_versioned.py`)](../../../runs/TASK-002/run_005_diffab_boltz2_20261123_115030_1fa275/code/original/execution/rebuild_ledger_versioned.py)
- [Run code (`original/execution/s01/run_diffab.sh`)](../../../runs/TASK-002/run_005_diffab_boltz2_20261123_115030_1fa275/code/original/execution/s01/run_diffab.sh)
- [Run code (`original/execution/s01/run_diffab_r3.sh`)](../../../runs/TASK-002/run_005_diffab_boltz2_20261123_115030_1fa275/code/original/execution/s01/run_diffab_r3.sh)
- [Run code (`original/execution/s03/integrity_gate.py`)](../../../runs/TASK-002/run_005_diffab_boltz2_20261123_115030_1fa275/code/original/execution/s03/integrity_gate.py)
- [Run code (`original/execution/s03/integrity_gate_v2.py`)](../../../runs/TASK-002/run_005_diffab_boltz2_20261123_115030_1fa275/code/original/execution/s03/integrity_gate_v2.py)
- [Run code (`original/execution/s03/regen_v1_failure_report.py`)](../../../runs/TASK-002/run_005_diffab_boltz2_20261123_115030_1fa275/code/original/execution/s03/regen_v1_failure_report.py)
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
