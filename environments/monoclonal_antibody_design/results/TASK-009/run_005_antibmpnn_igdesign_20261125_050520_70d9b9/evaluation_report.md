# Evaluation report — TASK-009 / run_005_antibmpnn_igdesign_20261125_050520_70d9b9

- **Task ID:** `TASK-009` (`task_009_trem2_scfv_design`)
- **Run ID:** `run_005_antibmpnn_igdesign_20261125_050520_70d9b9`
- **Machine-readable record:** [`evaluation.json`](evaluation.json)
- **Evaluation method:** `AI` (rubric-grounded AI scoring from archived repository evidence)
- **Evaluator:** `Nagajyothi12345`
- **Evaluation status:** `completed` — means all four stages were assessed from available repository evidence (no `null` stage scores), **even when the underlying scientific execution was `partial` or failed**. It does **not** imply that the underlying scientific run completed successfully.
- **Underlying run execution status:** `completed` (from [`provenance.json`](provenance.json); record kind: `scientific_execution_archive`)

## Score summary

| Stage | Classification | Label | Regression (0–10) | Score justification |
|---|---:|---|---:|---|
| `hypothesis_generation` | 1 | Valid | 9.0 | either candidate above 0.8987 or documented negative pre-decided |
| `workflow_planning` | 1 | Correct | 9.0 | echo verification before inclusion; native scales; independent review |
| `workflow_execution` | 1 | Successful | 9.0 | 15 echo-verified complexes; review accept_with_notes, no unresolved requirements |
| `outcome` | 1 | Accepted | 9.0 | valid negative preserved; matched_reference_finding.json; independently reviewed |

## Run context

**Record 5**  Specialist aggregation of the four accepted routes into one matched TREM2 report (15 echo-verified candidate complexes), benchmark comparison and reference comparison with a valid-negative conclusion · specialist.
**Verified session**  `task9_subagent` · `20261125_050520_70d9b9`.
**Chat-to-result support**  Yes · record 8.

## 1. Hypothesis generation — Valid (`classification: 1`, `regression: 9.0/10`)

**Score justification:** either candidate above 0.8987 or documented negative pre-decided

**Evidence & limitations:** Cited: [task definition](../../../tasks/TASK-009-trem2-scfv-design/task.md), [benchmark definition](../../../benchmark/definitions/TASK-009/reference.md), [workflow record](../../../runs/TASK-009/run_005_antibmpnn_igdesign_20261125_050520_70d9b9/workflow.md), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-009/run_005_antibmpnn_igdesign_20261125_050520_70d9b9/logs/agent_scientist_log.md), [scientific report](scientific_report.md). Limitations: All primary stage artifacts are present in the repository.

Pooling the four accepted route packages under one matched protocol would show whether any route produced a candidate whose Boltz2 ipTM exceeded the 0.8987 reference control.

The specialist session did not design new candidates. It asked whether the existing records 1–4, re-scored under a single matched protocol with the same TREM2 construct and Boltz2 settings, supported any improvement claim. The control was the unmodified reference scFv scored identically, and the expected outcome was either a candidate above 0.8987 or a documented negative.

## 2. Workflow planning — Correct (`classification: 1`, `regression: 9.0/10`)

**Score justification:** echo verification before inclusion; native scales; independent review

**Evidence & limitations:** Cited: [run configuration](../../../config/tasks/TASK-009/run_005_antibmpnn_igdesign_20261125_050520_70d9b9.json), [workflow record](../../../runs/TASK-009/run_005_antibmpnn_igdesign_20261125_050520_70d9b9/workflow.md), [input manifest](../../../runs/TASK-009/run_005_antibmpnn_igdesign_20261125_050520_70d9b9/input_manifest.json), [run code (`original/src/aggregate_trem2_results.py`)](../../../runs/TASK-009/run_005_antibmpnn_igdesign_20261125_050520_70d9b9/code/original/src/aggregate_trem2_results.py), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-009/run_005_antibmpnn_igdesign_20261125_050520_70d9b9/logs/agent_scientist_log.md). Limitations: All primary stage artifacts are present in the repository.

Generate designed_sequences.fasta, shortlist.csv, metrics.json, benchmark_comparison.csv, report.md and reference_comparison.csv from the four accepted run packages via src/aggregate_trem2_results.py; keep native scales (ipTM/pTM 0–1, pLDDT raw 0–1, PDE lower is better); exclude ESMFold/ProteinMPNN values from Boltz2 comparisons; independent result review.

The aggregation was to read only the four accepted packages listed in metrics.json provenance and to verify submitted scFv sequences against PDB echoes before inclusion. Published catalog values were to be shown as external context only, with every delta computed against the matched execution control. The ledger required a post-validation result review through the saved hierarchy.

## 3. Workflow execution — Successful (`classification: 1`, `regression: 9.0/10`)

**Score justification:** 15 echo-verified complexes; review accept_with_notes, no unresolved requirements

**Evidence & limitations:** Cited: [provenance record](provenance.json), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-009/run_005_antibmpnn_igdesign_20261125_050520_70d9b9/logs/agent_scientist_log.md), [execution log (`execution_summary.md`)](../../../runs/TASK-009/run_005_antibmpnn_igdesign_20261125_050520_70d9b9/logs/execution_summary.md), [run code (`original/src/aggregate_trem2_results.py`)](../../../runs/TASK-009/run_005_antibmpnn_igdesign_20261125_050520_70d9b9/code/original/src/aggregate_trem2_results.py), [result package report](REPORT.md). Limitations: All primary stage artifacts are present in the repository.

Aggregation produced 15 echo-sequence-verified candidate complexes across routes R1–R4 with reference_comparison.csv and benchmark_comparison.csv; four ledger stages completed; the post-validation result review leaf sa-0-730aa776 returned accept_with_notes with no unresolved requirements and a separate preflight review sa-0-3364f2be audited the research package and execution plan.

The aggregated table lists per route: R1 4 candidates, best cand10 0.7969 (range 0.3062–0.7969, delta -0.1018); R2 4 candidates, best cand067 0.8618 (range 0.7326–0.8618, delta -0.0369); R3 4 candidates, best cand032 0.7413 (range 0.3633–0.7413, delta -0.1574); R4 3 candidates, best s2_cand13 0.6039 (range 0.3125–0.6039, delta -0.2948). The reference control scored ipTM 0.8987, pTM 0.9316, complex pLDDT 0.9424, PDE 0.3989. The scFv architecture is VH 1–123 / (G4S)3 linker 124–138 / VL 139–245 with CDR-local edits only.

## 4. Outcome — Accepted (`classification: 1`, `regression: 9.0/10`)

**Score justification:** valid negative preserved; matched_reference_finding.json; independently reviewed

**Evidence & limitations:** Cited: [result package report](REPORT.md), [scientific report](scientific_report.md), [provenance record](provenance.json), [shortlist](shortlist.csv), [candidates table](candidates.csv), [metrics table](metrics.csv), [benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-009/comparisons/agent_scientist_vs_reference.md). Limitations: All primary stage artifacts are present in the repository.

No candidate improved interface confidence over the reference: all 15 candidates scored below 0.8987 on ipTM and below the control on every reported directional complex score, so matched_reference_numeric_gain is false and the valid negative was preserved rather than optimized away.

matched_reference_finding.json states that all 15 candidates were worse than the matched reference on ipTM, pTM, complex pLDDT and available PDE, and sets confirmed_paper_equivalent_benchmark_win false. base_vs_specialist.json records the comparison to the earlier normal-agent runs as a pooled review of reused science, not a controlled experiment. Affinity, TREM2 agonism/antagonism and cellular activity were not measured; no glycans or experimental epitope map were supplied.

## Supporting repository evidence

- [Task definition](../../../tasks/TASK-009-trem2-scfv-design/task.md)
- [Benchmark definition](../../../benchmark/definitions/TASK-009/reference.md)
- [Run configuration](../../../config/tasks/TASK-009/run_005_antibmpnn_igdesign_20261125_050520_70d9b9.json)
- [Workflow record](../../../runs/TASK-009/run_005_antibmpnn_igdesign_20261125_050520_70d9b9/workflow.md)
- [Input manifest](../../../runs/TASK-009/run_005_antibmpnn_igdesign_20261125_050520_70d9b9/input_manifest.json)
- [Execution log (`agent_scientist_log.md`)](../../../runs/TASK-009/run_005_antibmpnn_igdesign_20261125_050520_70d9b9/logs/agent_scientist_log.md)
- [Execution log (`execution_summary.md`)](../../../runs/TASK-009/run_005_antibmpnn_igdesign_20261125_050520_70d9b9/logs/execution_summary.md)
- [Run code (`original/src/aggregate_trem2_results.py`)](../../../runs/TASK-009/run_005_antibmpnn_igdesign_20261125_050520_70d9b9/code/original/src/aggregate_trem2_results.py)
- [Run code (`referenced/c66a6d8a3cdd_aggregate_trem2_results.py`)](../../../runs/TASK-009/run_005_antibmpnn_igdesign_20261125_050520_70d9b9/code/referenced/c66a6d8a3cdd_aggregate_trem2_results.py)
- [Run code (`reused_base/run_001_antibmpnn_matched/task009_stage0_verify.py`)](../../../runs/TASK-009/run_005_antibmpnn_igdesign_20261125_050520_70d9b9/code/reused_base/run_001_antibmpnn_matched/task009_stage0_verify.py)
- [Run code (`reused_base/run_002_igdesign_local/gates_and_payloads.py`)](../../../runs/TASK-009/run_005_antibmpnn_igdesign_20261125_050520_70d9b9/code/reused_base/run_002_igdesign_local/gates_and_payloads.py)
- [Run code (`reused_base/run_002_igdesign_local/igdesign_preflight_t009.py`)](../../../runs/TASK-009/run_005_antibmpnn_igdesign_20261125_050520_70d9b9/code/reused_base/run_002_igdesign_local/igdesign_preflight_t009.py)
- [Run code (`reused_base/run_002_igdesign_local/run_igdesign_mmap.py`)](../../../runs/TASK-009/run_005_antibmpnn_igdesign_20261125_050520_70d9b9/code/reused_base/run_002_igdesign_local/run_igdesign_mmap.py)
- [Result package report](REPORT.md)
- [Scientific report](scientific_report.md)
- [Provenance record](provenance.json)
- [Shortlist](shortlist.csv)
- [Candidates table](candidates.csv)
- [Metrics table](metrics.csv)
- [Benchmark comparison](benchmark_comparison.csv)
- [Archived run metadata](run.json)
- [Task benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-009/comparisons/agent_scientist_vs_reference.md)
- [Task benchmark comparison (`agent_scientist_vs_specialist.md`)](../../../benchmark/evaluation/TASK-009/comparisons/agent_scientist_vs_specialist.md)
- [Task benchmark comparison (`specialist_vs_reference.md`)](../../../benchmark/evaluation/TASK-009/comparisons/specialist_vs_reference.md)
