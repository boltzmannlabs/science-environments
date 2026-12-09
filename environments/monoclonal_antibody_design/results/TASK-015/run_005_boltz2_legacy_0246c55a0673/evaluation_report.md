# Evaluation report — TASK-015 / run_005_boltz2_legacy_0246c55a0673

- **Task ID:** `TASK-015` (`task_015_il36r_igdesign_cdr_redesign`)
- **Run ID:** `run_005_boltz2_legacy_0246c55a0673`
- **Machine-readable record:** [`evaluation.json`](evaluation.json)
- **Evaluation method:** `AI` (rubric-grounded AI scoring from archived repository evidence)
- **Evaluator:** `Nagajyothi12345`
- **Evaluation status:** `completed` — means all four stages were assessed from available repository evidence (no `null` stage scores), **even when the underlying scientific execution was `partial` or failed**. It does **not** imply that the underlying scientific run completed successfully.
- **Underlying run execution status:** `completed` (from [`provenance.json`](provenance.json); record kind: `scientific_execution_archive`)

## Score summary

| Stage | Classification | Label | Regression (0–10) | Score justification |
|---|---:|---|---:|---|
| `hypothesis_generation` | 1 | Valid | 9.0 | candidate below the native would be a genuine gain |
| `workflow_planning` | 1 | Correct | 8.5 | exact sequence verification of every model planned |
| `workflow_execution` | 1 | Successful | 9.0 | transcription error excluded with corrected resubmission recorded |
| `outcome` | 1 | Accepted | 8.5 | no candidate beat native; comparison rows kept separate |

## Run context

**Record 5**  Shared Boltz2 Fv structural evaluation of the 13-member panel · normal agent.
**Chat-to-result support**  Yes · record 8.

## 1. Hypothesis generation — Valid (`classification: 1`, `regression: 9.0/10`)

**Score justification:** candidate below the native would be a genuine gain

**Evidence & limitations:** Cited: [task definition](../../../tasks/TASK-015-il36r-igdesign-cdr-redesign/task.md), [benchmark definition](../../../benchmark/definitions/TASK-015/reference.md), [workflow record](../../../runs/TASK-015/run_005_boltz2_legacy_0246c55a0673/workflow.md), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-015/run_005_boltz2_legacy_0246c55a0673/logs/agent_scientist_log.md), [scientific report](scientific_report.md). Limitations: All primary stage artifacts are present in the repository.

A 13-member Fv panel (native reference plus top-3 from each of the four generation routes) folded by Boltz-2 under matched settings and framework-aligned onto the 6U6U crystal would show whether any redesigned candidate keeps native-like Fv geometry.

The structural lane asked whether IgDesign- or AntiBMPNN-derived HCDR variants, paired with the native VL and folded without the antigen, deviate from the experimental 6U6U Fv by less than or comparable to the native control's own Boltz-2 deviation, measured over N/Cα/C/O backbone atoms after a framework Kabsch fit. The native control anchors the scale: its deviation is the predictor's floor, and a candidate below the native would be a genuine gain within this predictor.

## 2. Workflow planning — Correct (`classification: 1`, `regression: 8.5/10`)

**Score justification:** exact sequence verification of every model planned

**Evidence & limitations:** Cited: [run configuration](../../../config/tasks/TASK-015/run_005_boltz2_legacy_0246c55a0673.json), [workflow record](../../../runs/TASK-015/run_005_boltz2_legacy_0246c55a0673/workflow.md), [input manifest](../../../runs/TASK-015/run_005_boltz2_legacy_0246c55a0673/input_manifest.json), [run code (`analyze_boltz2.py`)](../../../runs/TASK-015/run_005_boltz2_legacy_0246c55a0673/code/analyze_boltz2.py), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-015/run_005_boltz2_legacy_0246c55a0673/logs/agent_scientist_log.md). Limitations: All primary stage artifacts are present in the repository.

Saved `boltz2_panel.json` of 12 designs plus reference with exact sequence pairs, Boltz-2 prediction under matched settings, exact VH/VL sequence verification of every model, and framework Kabsch fit with per-region HCDR1/HCDR2/HCDR3/HCDR123/Fv deviation versus 6U6U.

The panel was assembled from records 1–4 (three per route) so that generator and scope could be compared within one predictor; AntiBMPNN members were the fixed recorded panels in descending-NLL order. `benchmark_comparison.csv` was planned to keep this run's Boltz-2 values separate from the published ABB2/ABB3/ABB3-LM/ESMFold rows and from the raw IgDesign AAR rows of records 1–2.

## 3. Workflow execution — Successful (`classification: 1`, `regression: 9.0/10`)

**Score justification:** transcription error excluded with corrected resubmission recorded

**Evidence & limitations:** Cited: [provenance record](provenance.json), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-015/run_005_boltz2_legacy_0246c55a0673/logs/agent_scientist_log.md), [execution log (`execution_summary.md`)](../../../runs/TASK-015/run_005_boltz2_legacy_0246c55a0673/logs/execution_summary.md), [run code (`analyze_boltz2.py`)](../../../runs/TASK-015/run_005_boltz2_legacy_0246c55a0673/code/analyze_boltz2.py), [result package report](REPORT.md). Limitations: All primary stage artifacts are present in the repository.

Boltz-2 accepted 13 models (reference doc 6afb16c5d29658acc30565c0 and twelve candidates, docs 6afb16ec… through 6afb1768…), each sequence-verified; deviations were computed against the 6U6U crystal after framework alignment, giving 12 ranked candidates and the native control. An earlier submission (doc 6afb1723d29658acc30565dd) carried a single VL transcription error (RLASGGVDR for RLASGVPDR at position 58) and was excluded with the corrected job 6afb1748d29658acc30565ea resubmitted; the exclusion is recorded in `job_map.json`.

Record 8's audit reused the 13 downloaded predictions throughout, reran no scientific jobs, and verified all typed payloads against the panel. Lineage "Independent completed generation run".

## 4. Outcome — Accepted (`classification: 1`, `regression: 8.5/10`)

**Score justification:** no candidate beat native; comparison rows kept separate

**Evidence & limitations:** Cited: [result package report](REPORT.md), [scientific report](scientific_report.md), [provenance record](provenance.json), [shortlist](shortlist.csv), [candidates table](candidates.csv), [metrics table](metrics.csv), [benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-015/comparisons/agent_scientist_vs_reference.md). Limitations: All primary stage artifacts are present in the repository.

Native control Fv 0.3178 Å (HCDR1 0.5299, HCDR2 0.3994, HCDR3 0.3713, HCDR123 0.43). Lowest candidate Fv antibmpnn_hcdr3_top3 0.4022 Å; lowest candidate HCDR3 igdesign_hcdr123_top2 0.6926 Å; highest candidate Fv antibmpnn_hcdr123_top3 0.6374 Å. No candidate beat the native control on whole Fv.

`benchmark_comparison.csv` carries 20 rows including the raw IgDesign AAR (HCDR3 0.583/0.833; HCDR123 1-shot 0.75/0.625/0.583, best-of-100 1.00/0.75/0.83). Status `completed`, computational evaluation, affinity not measured. Not established: published-row comparability (Boltz-2 is not a benchmark scRMSD predictor), binding or function.

## Supporting repository evidence

- [Task definition](../../../tasks/TASK-015-il36r-igdesign-cdr-redesign/task.md)
- [Benchmark definition](../../../benchmark/definitions/TASK-015/reference.md)
- [Run configuration](../../../config/tasks/TASK-015/run_005_boltz2_legacy_0246c55a0673.json)
- [Workflow record](../../../runs/TASK-015/run_005_boltz2_legacy_0246c55a0673/workflow.md)
- [Input manifest](../../../runs/TASK-015/run_005_boltz2_legacy_0246c55a0673/input_manifest.json)
- [Execution log (`agent_scientist_log.md`)](../../../runs/TASK-015/run_005_boltz2_legacy_0246c55a0673/logs/agent_scientist_log.md)
- [Execution log (`execution_summary.md`)](../../../runs/TASK-015/run_005_boltz2_legacy_0246c55a0673/logs/execution_summary.md)
- [Run code (`analyze_boltz2.py`)](../../../runs/TASK-015/run_005_boltz2_legacy_0246c55a0673/code/analyze_boltz2.py)
- [Run code (`build_panel.py`)](../../../runs/TASK-015/run_005_boltz2_legacy_0246c55a0673/code/build_panel.py)
- [Run code (`make_figures.py`)](../../../runs/TASK-015/run_005_boltz2_legacy_0246c55a0673/code/make_figures.py)
- [Result package report](REPORT.md)
- [Scientific report](scientific_report.md)
- [Provenance record](provenance.json)
- [Shortlist](shortlist.csv)
- [Candidates table](candidates.csv)
- [Metrics table](metrics.csv)
- [Benchmark comparison](benchmark_comparison.csv)
- [Archived run metadata](run.json)
- [Task benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-015/comparisons/agent_scientist_vs_reference.md)
- [Task benchmark comparison (`agent_scientist_vs_specialist.md`)](../../../benchmark/evaluation/TASK-015/comparisons/agent_scientist_vs_specialist.md)
- [Task benchmark comparison (`specialist_vs_reference.md`)](../../../benchmark/evaluation/TASK-015/comparisons/specialist_vs_reference.md)
