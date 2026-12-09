# Evaluation report — TASK-015 / run_004_antibmpnn_legacy_9d9b882000c9

- **Task ID:** `TASK-015` (`task_015_il36r_igdesign_cdr_redesign`)
- **Run ID:** `run_004_antibmpnn_legacy_9d9b882000c9`
- **Machine-readable record:** [`evaluation.json`](evaluation.json)
- **Evaluation status:** `completed` — indicates that all four evaluation stages were graded from preserved repository evidence (no `null` scores). This reflects **evaluation completion only** and does **not** imply that the underlying scientific run succeeded or completed.
- **Underlying run execution status:** `completed` (from [`provenance.json`](provenance.json); record kind: `scientific_execution_archive`)

## Score summary

| Stage | Classification | Label | Regression (0–10) | Score justification |
|---|---:|---|---:|---|
| `hypothesis_generation` | 1 | Valid | 8.0 | diversity and geometry questions; native control named |
| `workflow_planning` | 1 | Correct | 6.5 | same descending-NLL selection defect retained |
| `workflow_execution` | 1 | Successful | 7.5 | best-sample claim corrected to grounded 0.7115 |
| `outcome` | 1 | Accepted | 7.0 | no AAR; corrected best score disclosed |

## Run context

**Record 4**  AntiBMPNN fixed-backbone HCDR123 redesign · normal agent.
**Chat-to-result support**  Yes · record 8.

## 1. Hypothesis generation — Valid (`classification: 1`, `regression: 8.0/10`)

**Score justification:** diversity and geometry questions; native control named

The same AntiBMPNN fixed-backbone route masked to all three heavy CDRs (H 26–33, 51–58, 97–108) would produce a distinct 40-sequence pool whose top-scored members retain native-like Fv geometry under Boltz2, to be compared with the HCDR3-only panel.

The agent asked whether widening the mask to HCDR123 raises diversity (all 40 distinct versus 24 in the HCDR3-only pool) while still confining edits to the declared spans and preserving the VL, and whether the resulting three-member panel folds as close to the native as the HCDR3-only panel. The native control and the shared Boltz2 evaluation in record 5 were the comparators.

## 2. Workflow planning — Correct (`classification: 1`, `regression: 6.5/10`)

**Score justification:** same descending-NLL selection defect retained

Identical to record 3 with the HCDR123 mask: saved complex and declared edit mask, AntiBMPNN at 40 samples, three-member panel in descending reported score order, shared Boltz2 evaluation in record 5.

The workflow record states the AntiBMPNN selection used descending negative log likelihood, so the fixed panel is not a best-likelihood selection from the generation pool; the historical identifiers were retained. The mask matched the specialist W4 (H 26–33, 51–58, 97–108, 40 sequences).

## 3. Workflow execution — Successful (`classification: 1`, `regression: 7.5/10`)

**Score justification:** best-sample claim corrected to grounded 0.7115

AntiBMPNN returned 40 samples, all distinct, 40/40 native VL, zero outside-mask edits, all VH 119 aa; antibmpnn_hcdr123_top1–top3 were selected and evaluated in record 5.

Record 8's audit applied one data fix to this run: the best-sample claim was corrected to the grounded value (sample 17, score 0.7115) after the earlier 0.8013/sample 29 figure was found unverified; no inference was rerun. Lineage "Independent completed generation run".

## 4. Outcome — Accepted (`classification: 1`, `regression: 7.0/10`)

**Score justification:** no AAR; corrected best score disclosed

No AAR is reported for this design run; in the record-5 Boltz2 panel antibmpnn_hcdr123_top2 reached Fv 0.4822 Å, top1 0.5507 Å and top3 0.6374 Å (the highest candidate Fv), against the native control's 0.3178 Å. The corrected best AntiBMPNN score is sample 17 at 0.7115 (lower NLL preferred).

Status `completed`, computational evaluation, affinity not measured. Not established: likelihood-ranked selection, published-row comparison, binding or function.

## Supporting repository evidence

- [Task definition](../../../tasks/TASK-015-il36r-igdesign-cdr-redesign/task.md)
- [Benchmark definition](../../../benchmark/definitions/TASK-015/reference.md)
- [Run configuration](../../../config/tasks/TASK-015/run_004_antibmpnn_legacy_9d9b882000c9.json)
- [Workflow record](../../../runs/TASK-015/run_004_antibmpnn_legacy_9d9b882000c9/workflow.md)
- [Input manifest](../../../runs/TASK-015/run_004_antibmpnn_legacy_9d9b882000c9/input_manifest.json)
- [Execution log (`agent_scientist_log.md`)](../../../runs/TASK-015/run_004_antibmpnn_legacy_9d9b882000c9/logs/agent_scientist_log.md)
- [Execution log (`execution_summary.md`)](../../../runs/TASK-015/run_004_antibmpnn_legacy_9d9b882000c9/logs/execution_summary.md)
- [Run code (`prep_complex_pdb.py`)](../../../runs/TASK-015/run_004_antibmpnn_legacy_9d9b882000c9/code/prep_complex_pdb.py)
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
