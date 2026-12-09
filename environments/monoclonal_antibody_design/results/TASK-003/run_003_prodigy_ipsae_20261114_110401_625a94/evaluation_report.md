# Evaluation report — TASK-003 / run_003_prodigy_ipsae_20261114_110401_625a94

- **Task ID:** `TASK-003` (`task_003_pd1_framework_guided_cdr_design`)
- **Run ID:** `run_003_prodigy_ipsae_20261114_110401_625a94`
- **Machine-readable record:** [`evaluation.json`](evaluation.json)
- **Evaluation method:** `AI` (rubric-grounded AI scoring from archived repository evidence)
- **Evaluator:** `Nagajyothi12345`
- **Evaluation status:** `completed` — means all four stages were assessed from available repository evidence (no `null` stage scores), **even when the underlying scientific execution was `partial` or failed**. It does **not** imply that the underlying scientific run completed successfully.
- **Underlying run execution status:** `completed` (from [`provenance.json`](provenance.json); record kind: `scientific_execution_archive`)

## Score summary

| Stage | Classification | Label | Regression (0–10) | Score justification |
|---|---:|---|---:|---|
| `hypothesis_generation` | 1 | Valid | 8.0 | Corroborate-or-diverge ranking question, matched pairwise convention, control included |
| `workflow_planning` | 1 | Correct | 8.0 | Twelve-plus-one job plan, raw units, model reuse; no fallbacks |
| `workflow_execution` | 1 | Successful | 8.5 | All jobs verified against raw CSVs; no failures recorded |
| `outcome` | 1 | Accepted | 7.5 | Ranking claim supported; Prodigy unit meaning and ternary unresolved |

## Run context

**Record 3**  Follow-up evaluation · normal agent.
**Chat-to-result support**  Yes · record 7.

## 1. Hypothesis generation — Valid (`classification: 1`, `regression: 8.0/10`)

**Score justification:** Corroborate-or-diverge ranking question, matched pairwise convention, control included

**Evidence & limitations:** Cited: [task definition](../../../tasks/TASK-003-pd1-framework-guided-cdr-design/task.md), [benchmark definition](../../../benchmark/definitions/TASK-003/reference.md), [workflow record](../../../runs/TASK-003/run_003_prodigy_ipsae_20261114_110401_625a94/workflow.md), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-003/run_003_prodigy_ipsae_20261114_110401_625a94/logs/agent_scientist_log.md), [scientific report](scientific_report.md). Limitations: All primary stage artifacts are present in the repository.

The run asked whether Prodigy interface energies and ipSAE scores would rank the run_002 candidates and H965 control the same way Boltz2 ipTM did.

The hypothesis was that two independent interface scores, Prodigy predicted binding energy and the PAE-weighted asymmetric ipSAE, applied to the same run_002 Boltz2 models would either corroborate the Boltz2 ipTM ranking (PD1T3-019 leading, H965 control at 0.8953/0.7172) or expose complementary strengths among the five candidates. The evaluation covered the same five candidates and the H965 control as separate PD1:VH and PD1:VL records, so the comparison was matched to run_002's pairwise prediction convention.

## 2. Workflow planning — Correct (`classification: 1`, `regression: 8.0/10`)

**Score justification:** Twelve-plus-one job plan, raw units, model reuse; no fallbacks

**Evidence & limitations:** Cited: [run configuration](../../../config/tasks/TASK-003/run_003_prodigy_ipsae_20261114_110401_625a94.json), [workflow record](../../../runs/TASK-003/run_003_prodigy_ipsae_20261114_110401_625a94/workflow.md), [input manifest](../../../runs/TASK-003/run_003_prodigy_ipsae_20261114_110401_625a94/input_manifest.json), [run code (`historical_shared/assemble_metrics.py`)](../../../runs/TASK-003/run_003_prodigy_ipsae_20261114_110401_625a94/code/historical_shared/assemble_metrics.py), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-003/run_003_prodigy_ipsae_20261114_110401_625a94/logs/agent_scientist_log.md). Limitations: All primary stage artifacts are present in the repository.

The workflow was a follow-up evaluation: twelve Prodigy model runs and one ipSAE batch over the run_002 models, assembled into metrics and a benchmark comparison.

Stage 1 ran Prodigy on each of the six PD1:VH and six PD1:VL models (twelve evaluations) and recorded raw returned score units without unit interpretation. Stage 2 ran one ipSAE batch over the same models and recorded the PAE-weighted asymmetric interface score per pair. Stage 3 assembled the 24 rows into metrics.csv and a benchmark_comparison.csv with 22 rows against H965 under the identical protocol, saved the 13 native outputs under raw/, and extended run_002's metrics.csv with the same predictions. The route was WF4 (Prodigy plus ipSAE interface evaluation) in the task's four-workflow plan, and it reused the 12 run_002 Boltz2 models rather than regenerating structures.

## 3. Workflow execution — Successful (`classification: 1`, `regression: 8.5/10`)

**Score justification:** All jobs verified against raw CSVs; no failures recorded

**Evidence & limitations:** Cited: [provenance record](provenance.json), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-003/run_003_prodigy_ipsae_20261114_110401_625a94/logs/agent_scientist_log.md), [execution log (`execution_summary.md`)](../../../runs/TASK-003/run_003_prodigy_ipsae_20261114_110401_625a94/logs/execution_summary.md), [run code (`historical_shared/assemble_metrics.py`)](../../../runs/TASK-003/run_003_prodigy_ipsae_20261114_110401_625a94/code/historical_shared/assemble_metrics.py), [result package report](REPORT.md). Limitations: All primary stage artifacts are present in the repository.

All 12 Prodigy jobs and the single ipSAE job completed and were verified against raw CSVs, yielding 24 metric rows and 13 raw outputs.

The 12 Prodigy jobs and one ipSAE job were downloaded and verified against the raw CSVs; metrics.csv held 24 rows, benchmark_comparison.csv 22 rows and raw/ 13 native output files. PD1T3-019 led the summed VH/VL ipSAE ranking at 0.899311 VH and 0.815554 VL against H965 at 0.785058 VH and 0.269031 VL; PD1T3-038 had the lowest candidate Prodigy scores at -12.6 VH and -13.7 VL, with control differences of +0.5 VH and -4.0 VL raw units. The run_002 metrics.csv was extended with the same predictions. No job failure was recorded; values were left in raw units with no asserted interpretation.

## 4. Outcome — Accepted (`classification: 1`, `regression: 7.5/10`)

**Score justification:** Ranking claim supported; Prodigy unit meaning and ternary unresolved

**Evidence & limitations:** Cited: [result package report](REPORT.md), [scientific report](scientific_report.md), [provenance record](provenance.json), [shortlist](shortlist.csv), [candidates table](candidates.csv), [metrics table](metrics.csv), [benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-003/comparisons/agent_scientist_vs_reference.md). Limitations: All primary stage artifacts are present in the repository.

PD1T3-019 led ipSAE on both pairs (0.899/0.816 vs H965 0.785/0.269) while PD1T3-038 led Prodigy, so confidence and energy criteria identified complementary candidates.

The evaluation produced VH ipSAE 0.317890 to 0.899311 and VL ipSAE 0.181306 to 0.815554 across the candidates, with PD1T3-019 above the H965 control on both pairs and PD1T3-069 lowest on VH; Prodigy scores ranged -7.9 to -12.6 VH and -8.9 to -13.7 VL, with PD1T3-038 the most favourable and H965 at -13.1/-9.7. The two scores did not identify a single best candidate, which was reported as complementary strengths rather than reconciled. Not established: any affinity or functional measurement, the meaning of the raw Prodigy units, ternary-complex scoring (records remained pairwise), and any comparison with the paper's panel-level endpoints, which stayed unreproduced.

## Supporting repository evidence

- [Task definition](../../../tasks/TASK-003-pd1-framework-guided-cdr-design/task.md)
- [Benchmark definition](../../../benchmark/definitions/TASK-003/reference.md)
- [Run configuration](../../../config/tasks/TASK-003/run_003_prodigy_ipsae_20261114_110401_625a94.json)
- [Workflow record](../../../runs/TASK-003/run_003_prodigy_ipsae_20261114_110401_625a94/workflow.md)
- [Input manifest](../../../runs/TASK-003/run_003_prodigy_ipsae_20261114_110401_625a94/input_manifest.json)
- [Execution log (`agent_scientist_log.md`)](../../../runs/TASK-003/run_003_prodigy_ipsae_20261114_110401_625a94/logs/agent_scientist_log.md)
- [Execution log (`execution_summary.md`)](../../../runs/TASK-003/run_003_prodigy_ipsae_20261114_110401_625a94/logs/execution_summary.md)
- [Run code (`historical_shared/assemble_metrics.py`)](../../../runs/TASK-003/run_003_prodigy_ipsae_20261114_110401_625a94/code/historical_shared/assemble_metrics.py)
- [Run code (`historical_shared/assemble_run004.py`)](../../../runs/TASK-003/run_003_prodigy_ipsae_20261114_110401_625a94/code/historical_shared/assemble_run004.py)
- [Run code (`historical_shared/build_bundle.py`)](../../../runs/TASK-003/run_003_prodigy_ipsae_20261114_110401_625a94/code/historical_shared/build_bundle.py)
- [Run code (`historical_shared/build_complex.py`)](../../../runs/TASK-003/run_003_prodigy_ipsae_20261114_110401_625a94/code/historical_shared/build_complex.py)
- [Run code (`historical_shared/build_run004_comparison.py`)](../../../runs/TASK-003/run_003_prodigy_ipsae_20261114_110401_625a94/code/historical_shared/build_run004_comparison.py)
- [Run code (`historical_shared/build_spec_results.py`)](../../../runs/TASK-003/run_003_prodigy_ipsae_20261114_110401_625a94/code/historical_shared/build_spec_results.py)
- [Result package report](REPORT.md)
- [Scientific report](scientific_report.md)
- [Provenance record](provenance.json)
- [Shortlist](shortlist.csv)
- [Candidates table](candidates.csv)
- [Metrics table](metrics.csv)
- [Benchmark comparison](benchmark_comparison.csv)
- [Archived run metadata](run.json)
- [Task benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-003/comparisons/agent_scientist_vs_reference.md)
- [Task benchmark comparison (`agent_scientist_vs_specialist.md`)](../../../benchmark/evaluation/TASK-003/comparisons/agent_scientist_vs_specialist.md)
- [Task benchmark comparison (`specialist_vs_reference.md`)](../../../benchmark/evaluation/TASK-003/comparisons/specialist_vs_reference.md)
