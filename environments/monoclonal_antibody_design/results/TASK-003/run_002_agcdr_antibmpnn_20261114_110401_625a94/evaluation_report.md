# Evaluation report — TASK-003 / run_002_agcdr_antibmpnn_20261114_110401_625a94

- **Task ID:** `TASK-003` (`task_003_pd1_framework_guided_cdr_design`)
- **Run ID:** `run_002_agcdr_antibmpnn_20261114_110401_625a94`
- **Machine-readable record:** [`evaluation.json`](evaluation.json)
- **Evaluation method:** `AI` (rubric-grounded AI scoring from archived repository evidence)
- **Evaluator:** `Nagajyothi12345`
- **Evaluation status:** `completed` — means all four stages were assessed from available repository evidence (no `null` stage scores), **even when the underlying scientific execution was `partial` or failed**. It does **not** imply that the underlying scientific run completed successfully.
- **Underlying run execution status:** `completed` (from [`provenance.json`](provenance.json); record kind: `scientific_execution_archive`)

## Score summary

| Stage | Classification | Label | Regression (0–10) | Score justification |
|---|---:|---|---:|---|
| `hypothesis_generation` | 1 | Valid | 9.0 | Pre-decided ipTM metric, identical-procedure H965 comparator, surface contacts |
| `workflow_planning` | 1 | Correct | 8.5 | Explicit gates, freeze-before-scoring selection rule, named outputs |
| `workflow_execution` | 1 | Successful | 7.5 | Completed but Antibody_Numbering deadlocked, binding property absent, construct mismatch |
| `outcome` | 1 | Accepted | 6.5 | Headline comparison confounded by differing antigen constructs, pairwise only |

## Run context

**Record 2**  Evaluated design route · normal agent.
**Chat-to-result support**  Yes · record 7.

## 1. Hypothesis generation — Valid (`classification: 1`, `regression: 9.0/10`)

**Score justification:** Pre-decided ipTM metric, identical-procedure H965 comparator, surface contacts

**Evidence & limitations:** Cited: [task definition](../../../tasks/TASK-003-pd1-framework-guided-cdr-design/task.md), [benchmark definition](../../../benchmark/definitions/TASK-003/reference.md), [workflow record](../../../runs/TASK-003/run_002_agcdr_antibmpnn_20261114_110401_625a94/workflow.md), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-003/run_002_agcdr_antibmpnn_20261114_110401_625a94/logs/agent_scientist_log.md), [scientific report](scientific_report.md). Limitations: All primary stage artifacts are present in the repository.

AgCDR-Diff backbone sampling plus AntiBMPNN on the fixed framework was expected to yield PD-1 candidates predicted to bind the PD-L1-blocking surface better than the H965 control.

The hypothesis was that backbone diversification of the six CDRs with AgCDR-Diff, followed by AntiBMPNN sequence design on those backbones, would produce paired VH/VL candidates on the byte-protected IGHV3-23*01/IGKV1-5*01 framework whose Boltz2-predicted PD1:VH and PD1:VL complexes reach higher ipTM than the published H965 design (KD 81.6 nM) evaluated under the identical procedure, with contacts landing on the 4ZQK PD-L1-binding surface. The comparators were the H965 control predicted in-stack and the paper's panel aggregates (AUROC 0.76, EF1% 7.41, CDR-H3 AAR 0.317), which were kept as separate records.

## 2. Workflow planning — Correct (`classification: 1`, `regression: 8.5/10`)

**Score justification:** Explicit gates, freeze-before-scoring selection rule, named outputs

**Evidence & limitations:** Cited: [run configuration](../../../config/tasks/TASK-003/run_002_agcdr_antibmpnn_20261114_110401_625a94.json), [workflow record](../../../runs/TASK-003/run_002_agcdr_antibmpnn_20261114_110401_625a94/workflow.md), [input manifest](../../../runs/TASK-003/run_002_agcdr_antibmpnn_20261114_110401_625a94/input_manifest.json), [run code (`historical_shared/assemble_metrics.py`)](../../../runs/TASK-003/run_002_agcdr_antibmpnn_20261114_110401_625a94/code/historical_shared/assemble_metrics.py), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-003/run_002_agcdr_antibmpnn_20261114_110401_625a94/logs/agent_scientist_log.md). Limitations: All primary stage artifacts are present in the repository.

The workflow chained AgCDR-Diff backbones into AntiBMPNN sequences, applied framework gates, then screened five CDR-diverse candidates and the H965 control with Boltz2.

Stage 1 ran AgCDR-Diff (20 backbones) and AntiBMPNN (160 sequence samples) on the paper's paired-framework context with the PD-1 extracellular construct. Stage 2 applied the sequence and framework gates (FR byte-identity, CDR lengths, no Cys, novelty, mask verified 160/160) and retained 115 unique paired candidates. Stage 3 selected five CDR-diverse candidates before any structural scoring, with a minimum pairwise CDR Hamming distance of 32 across 60 positions. Stage 4 ran Boltz2 on the five candidates and the H965 control as separate PD1:VH and PD1:VL records, Antibody_Prediction for thermal stability, solubility and CDR assessment, and structural analysis of interface contacts and overlap with the PD-L1-binding surface; results went to candidates.csv, shortlist.csv, metrics.csv, sequences.fasta and structures/.

## 3. Workflow execution — Successful (`classification: 1`, `regression: 7.5/10`)

**Score justification:** Completed but Antibody_Numbering deadlocked, binding property absent, construct mismatch

**Evidence & limitations:** Cited: [provenance record](provenance.json), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-003/run_002_agcdr_antibmpnn_20261114_110401_625a94/logs/agent_scientist_log.md), [execution log (`execution_summary.md`)](../../../runs/TASK-003/run_002_agcdr_antibmpnn_20261114_110401_625a94/logs/execution_summary.md), [run code (`historical_shared/assemble_metrics.py`)](../../../runs/TASK-003/run_002_agcdr_antibmpnn_20261114_110401_625a94/code/historical_shared/assemble_metrics.py), [result package report](REPORT.md). Limitations: All primary stage artifacts are present in the repository.

AgCDR-Diff plus AntiBMPNN retained 115 gate-passing candidates from 160 samples, and Boltz2 scored five candidates plus the H965 control across 12 models.

AgCDR-Diff generated 20 backbones and AntiBMPNN 160 sequence samples; the gates retained 115 unique paired candidates with zero framework violations. Five candidates (PD1T3-011, 019, 038, 054, 069) were selected by CDR diversity and predicted with Boltz2 as pairwise PD1:VH and PD1:VL records, with the H965 control under the identical procedure, giving 12 models and 15 platform archives in raw_outputs. PD1T3-019 reached ipTM 0.9453 VH and 0.9163 VL with 75/67 contacts under 5 A, 26 surface-overlap residues and predicted Tm 79.0 C; the H965 control scored 0.8953 VH and 0.7172 VL. Two of five candidates exceeded the VH control and four exceeded the VL control. Antibody_Numbering deadlocked and the Antigen_Antibody_binding property was absent (connector contract drift); both were recorded rather than worked around.

## 4. Outcome — Accepted (`classification: 1`, `regression: 6.5/10`)

**Score justification:** Headline comparison confounded by differing antigen constructs, pairwise only

**Evidence & limitations:** Cited: [result package report](REPORT.md), [scientific report](scientific_report.md), [provenance record](provenance.json), [shortlist](shortlist.csv), [candidates table](candidates.csv), [metrics table](metrics.csv), [benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-003/comparisons/agent_scientist_vs_reference.md). Limitations: All primary stage artifacts are present in the repository.

The route delivered 115 gate-passing candidates and a five-candidate panel led by PD1T3-019 at ipTM 0.9453/0.9163 versus H965 0.8953/0.7172, all as pairwise predictions.

The screening panel gave ipTM VH 0.7218 to 0.9453 and VL 0.6770 to 0.9163 across the five candidates, with PD1T3-019 leading on both chains and 26 contacts on the declared PD-L1-binding surface; four of five candidates exceeded the H965 VL control and two exceeded the VH control. Predicted Tm ranged 68.3 to 80.2 C and all five had solubility score 1. The 115-candidate library, shortlist, sequences and 12 Boltz2 structures were saved. Not established: Boltz2 emitted pairwise (PD1:VH, PD1:VL) predictions rather than ternary complexes, the control and candidate antigen constructs differed (S93 33-145 vs C93 33-134), the paper's aggregate AUROC/EF/AAR values were not reproduced from released inputs and were never assigned to candidates, and nothing was experimentally measured; H965's 81.6 nM KD is the only measurement and was used as reference only.

## Supporting repository evidence

- [Task definition](../../../tasks/TASK-003-pd1-framework-guided-cdr-design/task.md)
- [Benchmark definition](../../../benchmark/definitions/TASK-003/reference.md)
- [Run configuration](../../../config/tasks/TASK-003/run_002_agcdr_antibmpnn_20261114_110401_625a94.json)
- [Workflow record](../../../runs/TASK-003/run_002_agcdr_antibmpnn_20261114_110401_625a94/workflow.md)
- [Input manifest](../../../runs/TASK-003/run_002_agcdr_antibmpnn_20261114_110401_625a94/input_manifest.json)
- [Execution log (`agent_scientist_log.md`)](../../../runs/TASK-003/run_002_agcdr_antibmpnn_20261114_110401_625a94/logs/agent_scientist_log.md)
- [Execution log (`execution_summary.md`)](../../../runs/TASK-003/run_002_agcdr_antibmpnn_20261114_110401_625a94/logs/execution_summary.md)
- [Run code (`historical_shared/assemble_metrics.py`)](../../../runs/TASK-003/run_002_agcdr_antibmpnn_20261114_110401_625a94/code/historical_shared/assemble_metrics.py)
- [Run code (`historical_shared/assemble_run004.py`)](../../../runs/TASK-003/run_002_agcdr_antibmpnn_20261114_110401_625a94/code/historical_shared/assemble_run004.py)
- [Run code (`historical_shared/build_bundle.py`)](../../../runs/TASK-003/run_002_agcdr_antibmpnn_20261114_110401_625a94/code/historical_shared/build_bundle.py)
- [Run code (`historical_shared/build_complex.py`)](../../../runs/TASK-003/run_002_agcdr_antibmpnn_20261114_110401_625a94/code/historical_shared/build_complex.py)
- [Run code (`historical_shared/build_run004_comparison.py`)](../../../runs/TASK-003/run_002_agcdr_antibmpnn_20261114_110401_625a94/code/historical_shared/build_run004_comparison.py)
- [Run code (`historical_shared/build_spec_results.py`)](../../../runs/TASK-003/run_002_agcdr_antibmpnn_20261114_110401_625a94/code/historical_shared/build_spec_results.py)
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
