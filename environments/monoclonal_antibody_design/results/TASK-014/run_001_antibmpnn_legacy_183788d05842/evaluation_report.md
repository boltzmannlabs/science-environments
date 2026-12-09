# Evaluation report — TASK-014 / run_001_antibmpnn_legacy_183788d05842

- **Task ID:** `TASK-014` (`task_014_fxi_igdesign_cdr_redesign`)
- **Run ID:** `run_001_antibmpnn_legacy_183788d05842`
- **Machine-readable record:** [`evaluation.json`](evaluation.json)
- **Evaluation method:** `AI` (rubric-grounded AI scoring from archived repository evidence)
- **Evaluator:** `Nagajyothi12345`
- **Evaluation status:** `completed` — means all four stages were assessed from available repository evidence (no `null` stage scores), **even when the underlying scientific execution was `partial` or failed**. It does **not** imply that the underlying scientific run completed successfully.
- **Underlying run execution status:** `completed` (from [`provenance.json`](provenance.json); record kind: `scientific_execution_archive`)

## Score summary

| Stage | Classification | Label | Regression (0–10) | Score justification |
|---|---:|---|---:|---|
| `hypothesis_generation` | 1 | Valid | 8.0 | control was unmodified Osocimab pair under identical Boltz2 settings |
| `workflow_planning` | 1 | Correct | 8.0 | validity checks before selection; backbone-redrawing tools rejected with reasons |
| `workflow_execution` | 1 | Successful | 8.5 | all 40 passed validity; models checked against submitted sequence |
| `outcome` | 1 | Accepted | 7.5 | predictor-relative; self-check 0.000 by construction |

## Run context

**Record 1**  Normal-agent fixed-backbone route · normal agent.
**Chat-to-result support**  Yes · record 5.

## 1. Hypothesis generation — Valid (`classification: 1`, `regression: 8.0/10`)

**Score justification:** control was unmodified Osocimab pair under identical Boltz2 settings

**Evidence & limitations:** Cited: [task definition](../../../tasks/TASK-014-fxi-igdesign-cdr-redesign/task.md), [benchmark definition](../../../benchmark/definitions/TASK-014/reference.md), [workflow record](../../../runs/TASK-014/run_001_antibmpnn_legacy_183788d05842/workflow.md), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-014/run_001_antibmpnn_legacy_183788d05842/logs/agent_scientist_log.md), [scientific report](scientific_report.md). Limitations: All primary stage artifacts are present in the repository.

AntiBMPNN fixed-backbone sequence design on the Osocimab Fv could recover native-like HCDR sequences while keeping the 6HHC-derived Fv geometry, measured as Boltz2-predicted deviation from the predicted native Fv.

The normal agent's first branch (written on 16 November as the Boltzmann-first lane per monoclonal.md §2) asked whether the hosted AntiBMPNN generator, restricted to the Osocimab VH editable positions 97–109 (HCDR3-only) or 26–33/51–58/97–109 (HCDR123) with framework and the 107-aa VL fixed, would produce candidates whose designed-scope recovery and Fv geometry compare favourably with the native. The control was the unmodified Osocimab VH/VL pair (VH 120 aa from PDB 6HHC), evaluated under identical Boltz2 settings so that every candidate deviation is relative to the predicted native rather than to the crystal.

## 2. Workflow planning — Correct (`classification: 1`, `regression: 8.0/10`)

**Score justification:** validity checks before selection; backbone-redrawing tools rejected with reasons

**Evidence & limitations:** Cited: [run configuration](../../../config/tasks/TASK-014/run_001_antibmpnn_legacy_183788d05842.json), [workflow record](../../../runs/TASK-014/run_001_antibmpnn_legacy_183788d05842/workflow.md), [input manifest](../../../runs/TASK-014/run_001_antibmpnn_legacy_183788d05842/input_manifest.json), [run code (`compute_scrmsd.py`)](../../../runs/TASK-014/run_001_antibmpnn_legacy_183788d05842/code/compute_scrmsd.py), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-014/run_001_antibmpnn_legacy_183788d05842/logs/agent_scientist_log.md). Limitations: All primary stage artifacts are present in the repository.

Four steps: AntiBMPNN generation at 20 sequences per scope, programmatic validity checks (VL identity, VH length, protected residues, mask), a five-per-scope selection rule, and Boltz2 Fv prediction with exact sequence echo and Cα framework fit.

The workflow record fixed generation_count=20 for each of the two separately labelled scopes, required that every output pass VL identity and protected-position checks before any selection, selected the panel of five per scope from unique sequences, and submitted ten candidate Fv models plus the native control to Boltz2 with sequence verification and a framework Cα superposition as the geometry measure. RF-Antibody and agcdr_diff were recorded as not selected because they redraw backbones and would violate the retain-backbone constraint; IgDesign reconstruction was assigned to the separate record 2.

## 3. Workflow execution — Successful (`classification: 1`, `regression: 8.5/10`)

**Score justification:** all 40 passed validity; models checked against submitted sequence

**Evidence & limitations:** Cited: [provenance record](provenance.json), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-014/run_001_antibmpnn_legacy_183788d05842/logs/agent_scientist_log.md), [execution log (`execution_summary.md`)](../../../runs/TASK-014/run_001_antibmpnn_legacy_183788d05842/logs/execution_summary.md), [run code (`compute_scrmsd.py`)](../../../runs/TASK-014/run_001_antibmpnn_legacy_183788d05842/code/compute_scrmsd.py), [result package report](REPORT.md). Limitations: All primary stage artifacts are present in the repository.

AntiBMPNN returned 40 samples, all 40 passed validity and deduplication, yielding 11 unique HCDR3-only and 15 unique HCDR123 sequences; five per scope were selected, giving 10 candidate sequence pairs. Boltz2 accepted 10 candidate models plus the native control, each checked against the submitted sequence.

The generator seed was not exposed by the hosted tool, so sample identity is carried by sequence hash rather than seed. The run completed as an independent generation (`lineage.relationship="Independent completed generation run"`, no parent or source runs). Record 5 later re-verified this package during its audit without rerunning inference: the figure was re-rendered so that all displayed numbers derive from `candidates.csv` at render time, the mean line was made occurrence-weighted (0.558 / 0.667 over 20 samples), and inventory hashes were refreshed.

## 4. Outcome — Accepted (`classification: 1`, `regression: 7.5/10`)

**Score justification:** predictor-relative; self-check 0.000 by construction

**Evidence & limitations:** Cited: [result package report](REPORT.md), [scientific report](scientific_report.md), [provenance record](provenance.json), [shortlist](shortlist.csv), [candidates table](candidates.csv), [metrics table](metrics.csv), [benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-014/comparisons/agent_scientist_vs_reference.md). Limitations: All primary stage artifacts are present in the repository.

Best designed-scope recovery 0.6923 (HCDR3-only) and 0.7241 (HCDR123), identical to the IgDesign 1-shot values in record 2 because both denominators are 13 and 29 positions. Geometry leader t014r001_hcdr123_scope_s05 has AAR 0.6897, nine substitutions, Fv deviation 0.3978 Å and HCDR3 deviation 1.3367 Å from the predicted native Fv.

The geometry results are predictor-relative: deviations are from Boltz2's own prediction of the native, with a self-check of 0.000 by construction, and are not comparable to the published ABB2/ABB3/ABB3-LM/ESMFold rows. The report states that affinity was not measured for the generated candidates. Status: `completed`, `evidence_type` computational evaluation, no base/specialist comparison claimed from this record alone.

## Supporting repository evidence

- [Task definition](../../../tasks/TASK-014-fxi-igdesign-cdr-redesign/task.md)
- [Benchmark definition](../../../benchmark/definitions/TASK-014/reference.md)
- [Run configuration](../../../config/tasks/TASK-014/run_001_antibmpnn_legacy_183788d05842.json)
- [Workflow record](../../../runs/TASK-014/run_001_antibmpnn_legacy_183788d05842/workflow.md)
- [Input manifest](../../../runs/TASK-014/run_001_antibmpnn_legacy_183788d05842/input_manifest.json)
- [Execution log (`agent_scientist_log.md`)](../../../runs/TASK-014/run_001_antibmpnn_legacy_183788d05842/logs/agent_scientist_log.md)
- [Execution log (`execution_summary.md`)](../../../runs/TASK-014/run_001_antibmpnn_legacy_183788d05842/logs/execution_summary.md)
- [Run code (`compute_scrmsd.py`)](../../../runs/TASK-014/run_001_antibmpnn_legacy_183788d05842/code/compute_scrmsd.py)
- [Run code (`echo_and_scrmsd.py`)](../../../runs/TASK-014/run_001_antibmpnn_legacy_183788d05842/code/echo_and_scrmsd.py)
- [Run code (`legacy_task_packaging/make_figures.py`)](../../../runs/TASK-014/run_001_antibmpnn_legacy_183788d05842/code/legacy_task_packaging/make_figures.py)
- [Run code (`legacy_task_packaging/verify_packaging.py`)](../../../runs/TASK-014/run_001_antibmpnn_legacy_183788d05842/code/legacy_task_packaging/verify_packaging.py)
- [Run code (`prep_fv_pdb.py`)](../../../runs/TASK-014/run_001_antibmpnn_legacy_183788d05842/code/prep_fv_pdb.py)
- [Run code (`select_candidates.py`)](../../../runs/TASK-014/run_001_antibmpnn_legacy_183788d05842/code/select_candidates.py)
- [Result package report](REPORT.md)
- [Scientific report](scientific_report.md)
- [Provenance record](provenance.json)
- [Shortlist](shortlist.csv)
- [Candidates table](candidates.csv)
- [Metrics table](metrics.csv)
- [Benchmark comparison](benchmark_comparison.csv)
- [Archived run metadata](run.json)
- [Task benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-014/comparisons/agent_scientist_vs_reference.md)
- [Task benchmark comparison (`agent_scientist_vs_specialist.md`)](../../../benchmark/evaluation/TASK-014/comparisons/agent_scientist_vs_specialist.md)
- [Task benchmark comparison (`specialist_vs_reference.md`)](../../../benchmark/evaluation/TASK-014/comparisons/specialist_vs_reference.md)
