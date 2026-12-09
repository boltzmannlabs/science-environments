# Evaluation report — TASK-009 / run_002_igdesign_legacy_781f05b0f194

- **Task ID:** `TASK-009` (`task_009_trem2_scfv_design`)
- **Run ID:** `run_002_igdesign_legacy_781f05b0f194`
- **Machine-readable record:** [`evaluation.json`](evaluation.json)
- **Evaluation method:** `AI` (rubric-grounded AI scoring from archived repository evidence)
- **Evaluator:** `Nagajyothi12345`
- **Evaluation status:** `completed` — means all four stages were assessed from available repository evidence (no `null` stage scores), **even when the underlying scientific execution was `partial` or failed**. It does **not** imply that the underlying scientific run completed successfully.
- **Underlying run execution status:** `completed` (from [`provenance.json`](provenance.json); record kind: `scientific_execution_archive`)

## Score summary

| Stage | Classification | Label | Regression (0–10) | Score justification |
|---|---:|---|---:|---|
| `hypothesis_generation` | 1 | Valid | 9.0 | raising ipTM above 0.8987 with matched reference control |
| `workflow_planning` | 1 | Correct | 8.0 | echo_exact_match gate; conditioning regions recorded in yaml |
| `workflow_execution` | 1 | Successful | 8.0 | v3 corrected panel superseded earlier mislabeled-input evaluation |
| `outcome` | 1 | Accepted | 8.0 | delta -0.0369 recorded; four ranked rows; affinity unmeasured |

## Run context

**Record 2**  Local IgDesign heavy-CDR redesign with the light chain and antigen in context (100 samples, 95 passing unique, 4 evaluated) and the v3 echo-verified panel · normal agent.
**Chat-to-result support**  Yes · record 6.

## 1. Hypothesis generation — Valid (`classification: 1`, `regression: 9.0/10`)

**Score justification:** raising ipTM above 0.8987 with matched reference control

**Evidence & limitations:** Cited: [task definition](../../../tasks/TASK-009-trem2-scfv-design/task.md), [benchmark definition](../../../benchmark/definitions/TASK-009/reference.md), [workflow record](../../../runs/TASK-009/run_002_igdesign_legacy_781f05b0f194/workflow.md), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-009/run_002_igdesign_legacy_781f05b0f194/logs/agent_scientist_log.md), [scientific report](scientific_report.md). Limitations: All primary stage artifacts are present in the repository.

Language-model inverse folding (IgDesign) conditioned on the reference VH/VL–TREM2 complex with the light chain and antigen present would sample heavy-CDR sequences more compatible with the native paratope than AntiBMPNN's chain-local sampling, raising ipTM above 0.8987.

The control was the same matched reference control (ipTM 0.8987). The light chain and VH framework were fixed; only the heavy CDRs were redesigned. The expectation was that conditioning on the paired light chain and the antigen would produce designs with higher interface confidence than the backbone-first route in record 1.

## 2. Workflow planning — Correct (`classification: 1`, `regression: 8.0/10`)

**Score justification:** echo_exact_match gate; conditioning regions recorded in yaml

**Evidence & limitations:** Cited: [run configuration](../../../config/tasks/TASK-009/run_002_igdesign_legacy_781f05b0f194.json), [workflow record](../../../runs/TASK-009/run_002_igdesign_legacy_781f05b0f194/workflow.md), [input manifest](../../../runs/TASK-009/run_002_igdesign_legacy_781f05b0f194/input_manifest.json), [run code (`gates_and_payloads.py`)](../../../runs/TASK-009/run_002_igdesign_legacy_781f05b0f194/code/gates_and_payloads.py), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-009/run_002_igdesign_legacy_781f05b0f194/logs/agent_scientist_log.md). Limitations: All primary stage artifacts are present in the repository.

IgDesign conditioning on the reference complex with a heavy-CDR mask (inputs/hcdr123_trem2.yaml); 100 samples; sequence gates for protected residues and uniqueness; Boltz2 matched complex prediction with exact model-sequence verification (echo_exact_match); rank by ipTM.

The plan recorded the conditioning regions and sampling settings in inputs/hcdr123_trem2.yaml. The sequence gate checked protected residues and deduplicated. Boltz2 evaluation was to include an echo_exact_match check that the model's input sequence equalled the submitted scFv, because an earlier panel had been evaluated with mislabeled inputs and was superseded by the v3 corrected panel.

## 3. Workflow execution — Successful (`classification: 1`, `regression: 8.0/10`)

**Score justification:** v3 corrected panel superseded earlier mislabeled-input evaluation

**Evidence & limitations:** Cited: [provenance record](provenance.json), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-009/run_002_igdesign_legacy_781f05b0f194/logs/agent_scientist_log.md), [execution log (`execution_summary.md`)](../../../runs/TASK-009/run_002_igdesign_legacy_781f05b0f194/logs/execution_summary.md), [run code (`gates_and_payloads.py`)](../../../runs/TASK-009/run_002_igdesign_legacy_781f05b0f194/code/gates_and_payloads.py), [result package report](REPORT.md). Limitations: All primary stage artifacts are present in the repository.

IgDesign returned 100 candidate rows, 95 passed the gates as unique candidates, and 4 candidates were accepted with echo_exact_match True: cand067 (ipTM 0.8618, pTM 0.9198, CDR pLDDT 94.2, 368 atom contacts within 5 Å), cand016 (0.8247), cand019 (0.8193) and cand001 (0.7326).

The candidates.csv holds 100 rows with hcdr1–3 sequences and independent cross-entropy losses per CDR. The v3 corrected panel replaced an earlier evaluation whose inputs were not sequence-verified; the corrected panel reports delta_vs_reference of -0.0369 (cand067), -0.0740 (cand016), -0.0794 (cand019) and -0.1661 (cand001) against the 0.8987 control. metrics.csv carries interface residue pairs (64 for cand067) and CDR pLDDT (94.2 for cand067, 84.95 for cand019).

## 4. Outcome — Accepted (`classification: 1`, `regression: 8.0/10`)

**Score justification:** delta -0.0369 recorded; four ranked rows; affinity unmeasured

**Evidence & limitations:** Cited: [result package report](REPORT.md), [scientific report](scientific_report.md), [provenance record](provenance.json), [shortlist](shortlist.csv), [candidates table](candidates.csv), [metrics table](metrics.csv), [benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-009/comparisons/agent_scientist_vs_reference.md). Limitations: All primary stage artifacts are present in the repository.

Best candidate cand067 reached ipTM 0.8618 against 0.8987 (delta -0.0369), the closest of the four routes to the control but still below it; the four evaluated candidates spanned 0.7326–0.8618.

benchmark_comparison.csv holds four rows under the scope "Matched complex predictions; corrected exact-input panel". The shortlist has four ranked rows. Affinity was not measured. The route established that heavy-CDR language-model redesign with paired context came within 0.037 ipTM of the native control, without exceeding it.

## Supporting repository evidence

- [Task definition](../../../tasks/TASK-009-trem2-scfv-design/task.md)
- [Benchmark definition](../../../benchmark/definitions/TASK-009/reference.md)
- [Run configuration](../../../config/tasks/TASK-009/run_002_igdesign_legacy_781f05b0f194.json)
- [Workflow record](../../../runs/TASK-009/run_002_igdesign_legacy_781f05b0f194/workflow.md)
- [Input manifest](../../../runs/TASK-009/run_002_igdesign_legacy_781f05b0f194/input_manifest.json)
- [Execution log (`agent_scientist_log.md`)](../../../runs/TASK-009/run_002_igdesign_legacy_781f05b0f194/logs/agent_scientist_log.md)
- [Execution log (`execution_summary.md`)](../../../runs/TASK-009/run_002_igdesign_legacy_781f05b0f194/logs/execution_summary.md)
- [Run code (`gates_and_payloads.py`)](../../../runs/TASK-009/run_002_igdesign_legacy_781f05b0f194/code/gates_and_payloads.py)
- [Run code (`igdesign_preflight_t009.py`)](../../../runs/TASK-009/run_002_igdesign_legacy_781f05b0f194/code/igdesign_preflight_t009.py)
- [Run code (`run_igdesign_mmap.py`)](../../../runs/TASK-009/run_002_igdesign_legacy_781f05b0f194/code/run_igdesign_mmap.py)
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
