# Evaluation report — TASK-015 / run_003_antibmpnn_legacy_6cf9f0b4e755

- **Task ID:** `TASK-015` (`task_015_il36r_igdesign_cdr_redesign`)
- **Run ID:** `run_003_antibmpnn_legacy_6cf9f0b4e755`
- **Machine-readable record:** [`evaluation.json`](evaluation.json)
- **Evaluation method:** `AI` (rubric-grounded AI scoring from archived repository evidence)
- **Evaluator:** `Nagajyothi12345`
- **Evaluation status:** `completed` — means all four stages were assessed from available repository evidence (no `null` stage scores), **even when the underlying scientific execution was `partial` or failed**. It does **not** imply that the underlying scientific run completed successfully.
- **Underlying run execution status:** `completed` (from [`provenance.json`](provenance.json); record kind: `scientific_execution_archive`)

## Score summary

| Stage | Classification | Label | Regression (0–10) | Score justification |
|---|---:|---|---:|---|
| `hypothesis_generation` | 1 | Valid | 8.0 | keeps light chain byte-identical; native as control |
| `workflow_planning` | 1 | Correct | 6.5 | descending score selection later recognised as direction error |
| `workflow_execution` | 1 | Successful | 7.0 | defect documented rather than corrected by re-selection |
| `outcome` | 1 | Accepted | 7.0 | no AAR reported; direction defect retained |

## Run context

**Record 3**  AntiBMPNN fixed-backbone HCDR3 redesign · normal agent.
**Chat-to-result support**  Yes · record 8.

## 1. Hypothesis generation — Valid (`classification: 1`, `regression: 8.0/10`)

**Score justification:** keeps light chain byte-identical; native as control

**Evidence & limitations:** Cited: [task definition](../../../tasks/TASK-015-il36r-igdesign-cdr-redesign/task.md), [benchmark definition](../../../benchmark/definitions/TASK-015/reference.md), [workflow record](../../../runs/TASK-015/run_003_antibmpnn_legacy_6cf9f0b4e755/workflow.md), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-015/run_003_antibmpnn_legacy_6cf9f0b4e755/logs/agent_scientist_log.md), [scientific report](scientific_report.md). Limitations: All primary stage artifacts are present in the repository.

Hosted AntiBMPNN fixed-backbone design on the 6U6U Spesolimab–IL-36R complex, masked to heavy 97–108 only, would yield 40 native-VL HCDR3 variants on the retained backbone whose Boltz2-predicted Fv geometry could be compared with the IgDesign lanes.

The agent asked whether the fixed-backbone generator, given the exact H/L/antigen structure and the declared edit mask, keeps the light chain byte-identical and confines all substitutions to HCDR3, and whether its three top-scored sequences are structurally tolerated. The native was again the control, and the structural measurement was the shared Boltz2 panel in record 5 rather than anything in this run.

## 2. Workflow planning — Correct (`classification: 1`, `regression: 6.5/10`)

**Score justification:** descending score selection later recognised as direction error

**Evidence & limitations:** Cited: [run configuration](../../../config/tasks/TASK-015/run_003_antibmpnn_legacy_6cf9f0b4e755.json), [workflow record](../../../runs/TASK-015/run_003_antibmpnn_legacy_6cf9f0b4e755/workflow.md), [input manifest](../../../runs/TASK-015/run_003_antibmpnn_legacy_6cf9f0b4e755/input_manifest.json), [run code (`prep_complex_pdb.py`)](../../../runs/TASK-015/run_003_antibmpnn_legacy_6cf9f0b4e755/code/prep_complex_pdb.py), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-015/run_003_antibmpnn_legacy_6cf9f0b4e755/logs/agent_scientist_log.md). Limitations: All primary stage artifacts are present in the repository.

Saved H/L/antigen structure with declared edit mask and exact native-chain mapping, AntiBMPNN generation at 40 samples, a three-member panel selected in descending reported score order, and evaluation in the shared Boltz2 run.

The agent selected the panel by descending AntiBMPNN score, which was later recognised as a direction error because the tool's score is a negative log likelihood for which lower is preferred; the workflow record keeps the historical panel identifiers and flags that they do not represent best-likelihood sequences. Reference backbone and mask were frozen in `stage_manifest_frozen.json` before generation in the specialist phase, and this run's mask matched the specialist W3 (H 97–108, antibmpnn_020, temperature 0.1, backbone noise 0).

## 3. Workflow execution — Successful (`classification: 1`, `regression: 7.0/10`)

**Score justification:** defect documented rather than corrected by re-selection

**Evidence & limitations:** Cited: [provenance record](provenance.json), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-015/run_003_antibmpnn_legacy_6cf9f0b4e755/logs/agent_scientist_log.md), [execution log (`execution_summary.md`)](../../../runs/TASK-015/run_003_antibmpnn_legacy_6cf9f0b4e755/logs/execution_summary.md), [run code (`prep_complex_pdb.py`)](../../../runs/TASK-015/run_003_antibmpnn_legacy_6cf9f0b4e755/code/prep_complex_pdb.py), [result package report](REPORT.md). Limitations: All primary stage artifacts are present in the repository.

AntiBMPNN returned 40 samples (24 distinct), 40/40 with native VL, zero outside-mask edits, all VH 119 aa; three were selected as antibmpnn_hcdr3_top1–top3 and evaluated in record 5.

Record 8's audit did not change this run's numbers; it verified packaging and hash resolution. The selection-direction defect was documented in the report rather than corrected by re-selection, so the panel is a fixed recorded panel, not a best-likelihood pick. Lineage "Independent completed generation run".

## 4. Outcome — Accepted (`classification: 1`, `regression: 7.0/10`)

**Score justification:** no AAR reported; direction defect retained

**Evidence & limitations:** Cited: [result package report](REPORT.md), [scientific report](scientific_report.md), [provenance record](provenance.json), [shortlist](shortlist.csv), [candidates table](candidates.csv), [metrics table](metrics.csv), [benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-015/comparisons/agent_scientist_vs_reference.md). Limitations: All primary stage artifacts are present in the repository.

No AAR is reported for this fixed-backbone design run; the scientific endpoint is the record-5 Boltz2 panel, where antibmpnn_hcdr3_top3 reached Fv 0.4022 Å (the lowest candidate Fv of the whole panel), top2 0.4778 Å and top1 0.5865 Å, against the native control's 0.3178 Å; top3's HCDR1/HCDR2/HCDR3 were 0.7235/0.5111/0.7288 Å.

Status `completed`, computational evaluation, affinity not measured. Not established: a likelihood-ranked selection from the pool (direction defect retained), any published-row comparison, binding or function.

## Supporting repository evidence

- [Task definition](../../../tasks/TASK-015-il36r-igdesign-cdr-redesign/task.md)
- [Benchmark definition](../../../benchmark/definitions/TASK-015/reference.md)
- [Run configuration](../../../config/tasks/TASK-015/run_003_antibmpnn_legacy_6cf9f0b4e755.json)
- [Workflow record](../../../runs/TASK-015/run_003_antibmpnn_legacy_6cf9f0b4e755/workflow.md)
- [Input manifest](../../../runs/TASK-015/run_003_antibmpnn_legacy_6cf9f0b4e755/input_manifest.json)
- [Execution log (`agent_scientist_log.md`)](../../../runs/TASK-015/run_003_antibmpnn_legacy_6cf9f0b4e755/logs/agent_scientist_log.md)
- [Execution log (`execution_summary.md`)](../../../runs/TASK-015/run_003_antibmpnn_legacy_6cf9f0b4e755/logs/execution_summary.md)
- [Run code (`prep_complex_pdb.py`)](../../../runs/TASK-015/run_003_antibmpnn_legacy_6cf9f0b4e755/code/prep_complex_pdb.py)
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
