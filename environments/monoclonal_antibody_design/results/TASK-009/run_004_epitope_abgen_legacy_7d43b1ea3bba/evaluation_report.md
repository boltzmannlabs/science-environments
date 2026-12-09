# Evaluation report — TASK-009 / run_004_epitope_abgen_legacy_7d43b1ea3bba

- **Task ID:** `TASK-009` (`task_009_trem2_scfv_design`)
- **Run ID:** `run_004_epitope_abgen_legacy_7d43b1ea3bba`
- **Machine-readable record:** [`evaluation.json`](evaluation.json)
- **Evaluation method:** `AI` (rubric-grounded AI scoring from archived repository evidence)
- **Evaluator:** `Nagajyothi12345`
- **Evaluation status:** `completed` — means all four stages were assessed from available repository evidence (no `null` stage scores), **even when the underlying scientific execution was `partial` or failed**. It does **not** imply that the underlying scientific run completed successfully.
- **Underlying run execution status:** `completed` (from [`provenance.json`](provenance.json); record kind: `scientific_execution_archive`)

## Score summary

| Stage | Classification | Label | Regression (0–10) | Score justification |
|---|---:|---|---:|---|
| `hypothesis_generation` | 1 | Valid | 8.5 | reach higher ipTM than the 0.8987 reference control |
| `workflow_planning` | 1 | Correct | 8.0 | 10/10 mask checks; CDR cysteine rule gate; exact match |
| `workflow_execution` | 1 | Successful | 8.0 | sample-0 cysteine-gate failure; one unverified prediction replaced |
| `outcome` | 1 | Accepted | 8.0 | weakest route, delta -0.2948; three comparison rows |

## Run context

**Record 4**  Local epitope-conditioned backbone generation (epitope_abgen, 4 samples, seed 2026) on a 20-residue TREM2 epitope with AntiBMPNN inverse folding (40 per backbone, 160 total, 94 passing) and 3 verified Boltz2 predictions · normal agent.
**Chat-to-result support**  Yes · record 6.

## 1. Hypothesis generation — Valid (`classification: 1`, `regression: 8.5/10`)

**Score justification:** reach higher ipTM than the 0.8987 reference control

**Evidence & limitations:** Cited: [task definition](../../../tasks/TASK-009-trem2-scfv-design/task.md), [benchmark definition](../../../benchmark/definitions/TASK-009/reference.md), [workflow record](../../../runs/TASK-009/run_004_epitope_abgen_legacy_7d43b1ea3bba/workflow.md), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-009/run_004_epitope_abgen_legacy_7d43b1ea3bba/logs/agent_scientist_log.md), [scientific report](scientific_report.md). Limitations: All primary stage artifacts are present in the repository.

Conditioning backbone generation on an explicit 20-residue TREM2 epitope would place the CDR loops against the epitope rather than the reference pose, and AntiBMPNN sequences on those backbones could reach higher ipTM than the 0.8987 reference control.

The control was the native-CDR reference at 0.8987. The framework was held fixed and only the CDR backbones (H 28–35, 53–60, 99–112; L 27–32, 50–52, 89–97) were regenerated with explicit chain-local masks. The expectation was that epitope-aware backbone sampling would produce more native-like interface geometry than unsupervised backbone diversification.

## 2. Workflow planning — Correct (`classification: 1`, `regression: 8.0/10`)

**Score justification:** 10/10 mask checks; CDR cysteine rule gate; exact match

**Evidence & limitations:** Cited: [run configuration](../../../config/tasks/TASK-009/run_004_epitope_abgen_legacy_7d43b1ea3bba.json), [workflow record](../../../runs/TASK-009/run_004_epitope_abgen_legacy_7d43b1ea3bba/workflow.md), [input manifest](../../../runs/TASK-009/run_004_epitope_abgen_legacy_7d43b1ea3bba/input_manifest.json), [run code (`antibmpnn_corr_sample0.py`)](../../../runs/TASK-009/run_004_epitope_abgen_legacy_7d43b1ea3bba/code/antibmpnn_corr_sample0.py), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-009/run_004_epitope_abgen_legacy_7d43b1ea3bba/logs/agent_scientist_log.md). Limitations: All primary stage artifacts are present in the repository.

Prepare epitope and feature tensors with explicit chain-local CDR masks (10/10 mask checks); epitope_abgen local core with 4 samples, seed 2026, max_tokens 384; local AntiBMPNN 40 sequences per backbone; sequence gates including the CDR cysteine rule; matched Boltz2 with exact sequence identity check.

The plan verified the input mask and the protected cysteine before generation. The gate required CDR-only substitutions, no noncanonical cysteine in the CDR and unique sequences. Boltz2 predictions were to be accepted only when the model's sequence matched the submitted scFv exactly.

## 3. Workflow execution — Successful (`classification: 1`, `regression: 8.0/10`)

**Score justification:** sample-0 cysteine-gate failure; one unverified prediction replaced

**Evidence & limitations:** Cited: [provenance record](provenance.json), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-009/run_004_epitope_abgen_legacy_7d43b1ea3bba/logs/agent_scientist_log.md), [execution log (`execution_summary.md`)](../../../runs/TASK-009/run_004_epitope_abgen_legacy_7d43b1ea3bba/logs/execution_summary.md), [run code (`antibmpnn_corr_sample0.py`)](../../../runs/TASK-009/run_004_epitope_abgen_legacy_7d43b1ea3bba/code/antibmpnn_corr_sample0.py), [result package report](REPORT.md). Limitations: All primary stage artifacts are present in the repository.

epitope_abgen produced 4 finite backbone samples; AntiBMPNN returned 160 sequences of which 94 passed the gates (0/25/32/37 per backbone); one prediction was unverified and replaced; 3 verified predictions were accepted: s2_cand13 (ipTM 0.6039, pTM 0.7904), s3_cand36 (0.5455) and s1_cand13 (0.3125).

Sample-0 designs failed the CDR cysteine gate entirely (0 passing). The evaluated panel had one prediction replaced because the original was unverified; only the three verified models entered the benchmark. Deltas versus 0.8987 were -0.2948 (s2_cand13), -0.3532 (s3_cand36) and -0.5862 (s1_cand13). The shortlist retains s2_cand13 as the single lead.

## 4. Outcome — Accepted (`classification: 1`, `regression: 8.0/10`)

**Score justification:** weakest route, delta -0.2948; three comparison rows

**Evidence & limitations:** Cited: [result package report](REPORT.md), [scientific report](scientific_report.md), [provenance record](provenance.json), [shortlist](shortlist.csv), [candidates table](candidates.csv), [metrics table](metrics.csv), [benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-009/comparisons/agent_scientist_vs_reference.md). Limitations: All primary stage artifacts are present in the repository.

Best candidate s2_cand13 reached ipTM 0.6039 against 0.8987 (delta -0.2948), the weakest of the four routes; sample-0 designs were eliminated by the cysteine gate and one prediction was replaced for lack of sequence verification.

benchmark_comparison.csv has three rows: the reference control 0.8987 (from run_001), the best corrected-epitope candidate 0.6039 and a pointer to the published reference values. Affinity was not measured. The route is a measured negative on the interface endpoint.

## Supporting repository evidence

- [Task definition](../../../tasks/TASK-009-trem2-scfv-design/task.md)
- [Benchmark definition](../../../benchmark/definitions/TASK-009/reference.md)
- [Run configuration](../../../config/tasks/TASK-009/run_004_epitope_abgen_legacy_7d43b1ea3bba.json)
- [Workflow record](../../../runs/TASK-009/run_004_epitope_abgen_legacy_7d43b1ea3bba/workflow.md)
- [Input manifest](../../../runs/TASK-009/run_004_epitope_abgen_legacy_7d43b1ea3bba/input_manifest.json)
- [Execution log (`agent_scientist_log.md`)](../../../runs/TASK-009/run_004_epitope_abgen_legacy_7d43b1ea3bba/logs/agent_scientist_log.md)
- [Execution log (`execution_summary.md`)](../../../runs/TASK-009/run_004_epitope_abgen_legacy_7d43b1ea3bba/logs/execution_summary.md)
- [Run code (`antibmpnn_corr_sample0.py`)](../../../runs/TASK-009/run_004_epitope_abgen_legacy_7d43b1ea3bba/code/antibmpnn_corr_sample0.py)
- [Run code (`antibmpnn_corr_sample1.py`)](../../../runs/TASK-009/run_004_epitope_abgen_legacy_7d43b1ea3bba/code/antibmpnn_corr_sample1.py)
- [Run code (`antibmpnn_corr_sample2.py`)](../../../runs/TASK-009/run_004_epitope_abgen_legacy_7d43b1ea3bba/code/antibmpnn_corr_sample2.py)
- [Run code (`antibmpnn_corr_sample3.py`)](../../../runs/TASK-009/run_004_epitope_abgen_legacy_7d43b1ea3bba/code/antibmpnn_corr_sample3.py)
- [Run code (`driver_v2.py`)](../../../runs/TASK-009/run_004_epitope_abgen_legacy_7d43b1ea3bba/code/driver_v2.py)
- [Run code (`plot_completed.py`)](../../../runs/TASK-009/run_004_epitope_abgen_legacy_7d43b1ea3bba/code/plot_completed.py)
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
