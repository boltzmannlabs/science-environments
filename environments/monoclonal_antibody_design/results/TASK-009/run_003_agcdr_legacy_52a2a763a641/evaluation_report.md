# Evaluation report — TASK-009 / run_003_agcdr_legacy_52a2a763a641

- **Task ID:** `TASK-009` (`task_009_trem2_scfv_design`)
- **Run ID:** `run_003_agcdr_legacy_52a2a763a641`
- **Machine-readable record:** [`evaluation.json`](evaluation.json)
- **Evaluation status:** `completed` — indicates that all four evaluation stages were graded from preserved repository evidence (no `null` scores). This reflects **evaluation completion only** and does **not** imply that the underlying scientific run succeeded or completed.
- **Underlying run execution status:** `completed` (from [`provenance.json`](provenance.json); record kind: `scientific_execution_archive`)

## Score summary

| Stage | Classification | Label | Regression (0–10) | Score justification |
|---|---:|---|---:|---|
| `hypothesis_generation` | 1 | Valid | 8.5 | higher ipTM than the 0.8987 fixed-backbone control |
| `workflow_planning` | 1 | Correct | 8.0 | CDR-constraint checks; echo_exact_match required for inclusion |
| `workflow_execution` | 1 | Successful | 8.0 | 40 sequences, four echo-verified predictions, candidates.csv and metrics.csv |
| `outcome` | 1 | Accepted | 8.0 | measured negative delta -0.1574; single-row shortlist |

## Run context

**Record 3**  AgCDR backbone diversification (8 samples, 10 steps) with AntiBMPNN inverse folding on the sample-7 backbone (40 sequences, 4 evaluated) · normal agent.
**Chat-to-result support**  Yes · record 6.

## 1. Hypothesis generation — Valid (`classification: 1`, `regression: 8.5/10`)

**Score justification:** higher ipTM than the 0.8987 fixed-backbone control

Resampling the CDR backbone with AgCDR before inverse folding would explore loop conformations the fixed reference backbone did not allow, and AntiBMPNN sequences designed on a diversified backbone could achieve higher ipTM than the 0.8987 fixed-backbone control.

The control was the native-CDR reference at ipTM 0.8987 under the same Boltz2 protocol. The antigen and framework were held fixed; only CDR backbone and sequence were allowed to change. The expectation was that a new loop conformation could position CDR residues for more favourable interface contacts.

## 2. Workflow planning — Correct (`classification: 1`, `regression: 8.0/10`)

**Score justification:** CDR-constraint checks; echo_exact_match required for inclusion

AgCDR with 8 samples and 10 steps on the reference Fv; select the sample-7 backbone; local AntiBMPNN 40 sequences on that backbone; framework and CDR-constraint checks before selection; Boltz2 matched evaluation with exact sequence identity check; retain the best candidate.

The workflow recorded the backbone selection (sample 7) and the inverse-folding sample count in run.json. The sequence panel came only from sample 7; the other seven backbones were not sequenced. Boltz2 evaluation required echo_exact_match True for inclusion.

## 3. Workflow execution — Successful (`classification: 1`, `regression: 8.0/10`)

**Score justification:** 40 sequences, four echo-verified predictions, candidates.csv and metrics.csv

AgCDR produced 8 backbone samples; AntiBMPNN on sample 7 returned 40 candidate sequences; 4 predictions passed the exact-sequence check: cand032 (ipTM 0.7413, pTM 0.8636), cand006 (0.7342), cand027 (0.6500) and cand036 (0.3633).

The candidates.csv lists 40 rows with source_row, pdb_name and heavy/light chain sequences. metrics.csv holds the four accepted predictions with doc_ids and echo_exact_match True. Deltas versus the 0.8987 control were -0.1574, -0.1645, -0.2487 and -0.5354. The shortlist retains cand032 as the single lead for this route.

## 4. Outcome — Accepted (`classification: 1`, `regression: 8.0/10`)

**Score justification:** measured negative delta -0.1574; single-row shortlist

Best candidate cand032 reached ipTM 0.7413 against 0.8987 (delta -0.1574); the evaluated range was 0.3633–0.7413; backbone diversification did not beat the fixed-backbone AntiBMPNN route (0.7969).

benchmark_comparison.csv holds four rows under the scope "n=4 top CDR-reDESIGNED candidates on agCDR sample-7 backbone". The shortlist has one row (cand032). Affinity was not measured. The route is a measured negative on the interface endpoint.

## Supporting repository evidence

- [Task definition](../../../tasks/TASK-009-trem2-scfv-design/task.md)
- [Benchmark definition](../../../benchmark/definitions/TASK-009/reference.md)
- [Run configuration](../../../config/tasks/TASK-009/run_003_agcdr_legacy_52a2a763a641.json)
- [Workflow record](../../../runs/TASK-009/run_003_agcdr_legacy_52a2a763a641/workflow.md)
- [Input manifest](../../../runs/TASK-009/run_003_agcdr_legacy_52a2a763a641/input_manifest.json)
- [Execution log (`agent_scientist_log.md`)](../../../runs/TASK-009/run_003_agcdr_legacy_52a2a763a641/logs/agent_scientist_log.md)
- [Execution log (`execution_summary.md`)](../../../runs/TASK-009/run_003_agcdr_legacy_52a2a763a641/logs/execution_summary.md)
- [Run code (`FAILED_v2_evidence.py`)](../../../runs/TASK-009/run_003_agcdr_legacy_52a2a763a641/code/FAILED_v2_evidence.py)
- [Run code (`task009_antibmpnn_local_v3.py`)](../../../runs/TASK-009/run_003_agcdr_legacy_52a2a763a641/code/task009_antibmpnn_local_v3.py)
- [Run code (`task009_run003_fetch.py`)](../../../runs/TASK-009/run_003_agcdr_legacy_52a2a763a641/code/task009_run003_fetch.py)
- [Run code (`task009_run003_submit.py`)](../../../runs/TASK-009/run_003_agcdr_legacy_52a2a763a641/code/task009_run003_submit.py)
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
