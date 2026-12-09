# Evaluation report — TASK-013 / run_001_antibmpnn_legacy_6687029d3f93

- **Task ID:** `TASK-013` (`task_013_c5_igdesign_cdr_redesign`)
- **Run ID:** `run_001_antibmpnn_legacy_6687029d3f93`
- **Machine-readable record:** [`evaluation.json`](evaluation.json)
- **Evaluation method:** `AI` (rubric-grounded AI scoring from archived repository evidence)
- **Evaluator:** `Nagajyothi12345`
- **Evaluation status:** `completed` — means all four stages were assessed from available repository evidence (no `null` stage scores), **even when the underlying scientific execution was `partial` or failed**. It does **not** imply that the underlying scientific run completed successfully.
- **Underlying run execution status:** `completed` (from [`provenance.json`](provenance.json); record kind: `scientific_execution_archive`)

## Score summary

| Stage | Classification | Label | Regression (0–10) | Score justification |
|---|---:|---|---:|---|
| `hypothesis_generation` | 1 | Valid | 8.0 | native Fv through identical Boltz2 and ESMFold lanes as control |
| `workflow_planning` | 1 | Correct | 8.0 | panel pre-fixed; metrics defined; scRMSD not a selection input |
| `workflow_execution` | 1 | Successful | 7.0 | completed fully but ESMFold track needed 12 failed launches |
| `outcome` | 1 | Accepted | 7.5 | candidate-versus-native not comparable to released native-versus-crystal rows |

## Run context

**Record 1**  Normal-agent matched route · normal agent.
**Chat-to-result support**  Yes · record 5.

## 1. Hypothesis generation — Valid (`classification: 1`, `regression: 8.0/10`)

**Score justification:** native Fv through identical Boltz2 and ESMFold lanes as control

**Evidence & limitations:** Cited: [task definition](../../../tasks/TASK-013-c5-igdesign-cdr-redesign/task.md), [benchmark definition](../../../benchmark/definitions/TASK-013/reference.md), [workflow record](../../../runs/TASK-013/run_001_antibmpnn_legacy_6687029d3f93/workflow.md), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-013/run_001_antibmpnn_legacy_6687029d3f93/logs/agent_scientist_log.md), [scientific report](scientific_report.md). Limitations: All primary stage artifacts are present in the repository.

AntiBMPNN redesign of the Eculizumab heavy-chain CDRs on the fixed 5I5K Fab–C5 backbone, under HCDR3-only and HCDR123 masks, would recover native CDR residues at a rate comparable to the released IgDesign inverse-folding rows while keeping the Fv fold close to the same-predictor native model.

The inputs were the Eculizumab Fv from PDB 5I5K (VH 122 aa, VL 107 aa) with editable VH positions 97–111 for HCDR3-only and 26–33/51–58/97–111 for HCDR123; VL and VH framework were fixed. Native CDRs were HCDR1 `GYIFSNYW`, HCDR2 `ILPGSGST`, HCDR3 `ARYFFGSSPNWYFDV`. The generator was AntiBMPNN at temperature 0.1, 100 sequences per scope, and the control was the native Fv pushed through the identical Boltz2 and ESMFold lanes so that candidate scRMSD is measured against the same-predictor native model and the native model itself against the 5I5K crystal.

## 2. Workflow planning — Correct (`classification: 1`, `regression: 8.0/10`)

**Score justification:** panel pre-fixed; metrics defined; scRMSD not a selection input

**Evidence & limitations:** Cited: [run configuration](../../../config/tasks/TASK-013/run_001_antibmpnn_legacy_6687029d3f93.json), [workflow record](../../../runs/TASK-013/run_001_antibmpnn_legacy_6687029d3f93/workflow.md), [input manifest](../../../runs/TASK-013/run_001_antibmpnn_legacy_6687029d3f93/input_manifest.json), [run code (`build_tables.py`)](../../../runs/TASK-013/run_001_antibmpnn_legacy_6687029d3f93/code/build_tables.py), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-013/run_001_antibmpnn_legacy_6687029d3f93/logs/agent_scientist_log.md). Limitations: All primary stage artifacts are present in the repository.

Four chained stages: generate 200 AntiBMPNN sequences, freeze a seven-pair evaluation panel, predict with two structure predictors, then measure recovery and geometry on one shared basis.

The panel was pre-fixed as two AntiBMPNN designs plus four IgDesign designs imported from record 3 plus the native control, so both generators would be scored on the same footing. Structures were to be predicted by Boltz2 on the Fv and by ESMFold on a VH–linker–VL construct, and metrics were defined as position-aligned native AAR plus Cα scRMSD after a framework fit, with candidate-versus-native and native-versus-crystal kept as separate comparisons. Selection was top-2 per pool by summed CDR AAR; scRMSD was not a selection input.

## 3. Workflow execution — Successful (`classification: 1`, `regression: 7.0/10`)

**Score justification:** completed fully but ESMFold track needed 12 failed launches

**Evidence & limitations:** Cited: [provenance record](provenance.json), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-013/run_001_antibmpnn_legacy_6687029d3f93/logs/agent_scientist_log.md), [execution log (`execution_summary.md`)](../../../runs/TASK-013/run_001_antibmpnn_legacy_6687029d3f93/logs/execution_summary.md), [run code (`build_tables.py`)](../../../runs/TASK-013/run_001_antibmpnn_legacy_6687029d3f93/code/build_tables.py), [result package report](REPORT.md). Limitations: All primary stage artifacts are present in the repository.

Two AntiBMPNN jobs (doc `6af6b120…` HCDR3-only and `6af6b13e…` HCDR123, later re-verified as `6afb34bb…672` and `6afb34cb…0d6`) returned 200 sequences that all passed the hard constraints; seven Boltz2 jobs and seven ESMFold models produced 14 accepted structures.

Constraint verification recorded 100/100 VL identical, VH length 122 and edits inside the mask for each scope, with 94 unique VH in the HCDR3-only pool and 100 in HCDR123. Six candidates plus native were predicted; one Boltz2 request (ig_hcdr3_s031, doc `6afb3cd1…`) carried a transcribed VH position 98 Y instead of the selected W and was excluded as a deviation, then replaced by a corrected submission (doc `6afb4636…`) so that all six candidates and native had sequence-verified models. Outcome counts were 200 generated, 6 selected, 14 structures evaluated, 2 predictors, 1 excluded deviation. The ESMFold track needed 12 failed local launches (ESMFoldConfig mismatch, missing embedding buffers, fp16 compute_tm crash) before a working fp32 run.

## 4. Outcome — Accepted (`classification: 1`, `regression: 7.5/10`)

**Score justification:** candidate-versus-native not comparable to released native-versus-crystal rows

**Evidence & limitations:** Cited: [result package report](REPORT.md), [scientific report](scientific_report.md), [provenance record](provenance.json), [shortlist](shortlist.csv), [candidates table](candidates.csv), [metrics table](metrics.csv), [benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-013/comparisons/agent_scientist_vs_reference.md). Limitations: All primary stage artifacts are present in the repository.

AntiBMPNN maximum HCDR3 AAR was 0.4000 in each 100-sample scope; the closest AntiBMPNN candidate Fv was ab_hcdr3only_s045 at 0.441 Å (Boltz2) and 0.221 Å (ESMFold) against the same-predictor native.

Across the shared panel, Boltz2 Fv scRMSD ranged 0.371–0.777 Å and ESMFold 0.139–0.594 Å, with the imported IgDesign designs ig_hcdr3_s002 (0.371/0.162 Å) and ig_hcdr3_s031 (0.437/0.139 Å) the closest; ab_hcdr123_s065 was the farthest (0.777 Å, HCDR3 2.718 Å). The native control sat 1.161 Å (Boltz2) and 1.266 Å (ESMFold) from the 5I5K crystal, against released native-versus-crystal references of 1.295 Å (ABB2), 1.302 Å (ABB3), 1.244 Å (ABB3-LM) and 1.204 Å (ESMFold). Candidate-versus-native values were therefore not comparable to the released native-versus-crystal rows, and affinity was not measured. Run status `completed`; run.json records lineage `source_runs: [run_002_igdesign_reconstruction]` as a shared evaluation.

## Supporting repository evidence

- [Task definition](../../../tasks/TASK-013-c5-igdesign-cdr-redesign/task.md)
- [Benchmark definition](../../../benchmark/definitions/TASK-013/reference.md)
- [Run configuration](../../../config/tasks/TASK-013/run_001_antibmpnn_legacy_6687029d3f93.json)
- [Workflow record](../../../runs/TASK-013/run_001_antibmpnn_legacy_6687029d3f93/workflow.md)
- [Input manifest](../../../runs/TASK-013/run_001_antibmpnn_legacy_6687029d3f93/input_manifest.json)
- [Execution log (`agent_scientist_log.md`)](../../../runs/TASK-013/run_001_antibmpnn_legacy_6687029d3f93/logs/agent_scientist_log.md)
- [Execution log (`execution_summary.md`)](../../../runs/TASK-013/run_001_antibmpnn_legacy_6687029d3f93/logs/execution_summary.md)
- [Run code (`build_tables.py`)](../../../runs/TASK-013/run_001_antibmpnn_legacy_6687029d3f93/code/build_tables.py)
- [Run code (`evaluate_aar.py`)](../../../runs/TASK-013/run_001_antibmpnn_legacy_6687029d3f93/code/evaluate_aar.py)
- [Run code (`make_figures.py`)](../../../runs/TASK-013/run_001_antibmpnn_legacy_6687029d3f93/code/make_figures.py)
- [Run code (`scrmsd_analysis.py`)](../../../runs/TASK-013/run_001_antibmpnn_legacy_6687029d3f93/code/scrmsd_analysis.py)
- [Result package report](REPORT.md)
- [Scientific report](scientific_report.md)
- [Provenance record](provenance.json)
- [Shortlist](shortlist.csv)
- [Candidates table](candidates.csv)
- [Metrics table](metrics.csv)
- [Benchmark comparison](benchmark_comparison.csv)
- [Archived run metadata](run.json)
- [Task benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-013/comparisons/agent_scientist_vs_reference.md)
- [Task benchmark comparison (`agent_scientist_vs_specialist.md`)](../../../benchmark/evaluation/TASK-013/comparisons/agent_scientist_vs_specialist.md)
- [Task benchmark comparison (`specialist_vs_reference.md`)](../../../benchmark/evaluation/TASK-013/comparisons/specialist_vs_reference.md)
