# Evaluation report — TASK-007 / run_004_antibmpnn_proteinmpnn_legacy_d1c68eb01bc3

- **Task ID:** `TASK-007` (`task_007_huj3_gp120_fixed_framework_design`)
- **Run ID:** `run_004_antibmpnn_proteinmpnn_legacy_d1c68eb01bc3`
- **Machine-readable record:** [`evaluation.json`](evaluation.json)
- **Evaluation method:** `AI` (rubric-grounded AI scoring from archived repository evidence)
- **Evaluator:** `Nagajyothi12345`
- **Evaluation status:** `completed` — means all four stages were assessed from available repository evidence (no `null` stage scores), **even when the underlying scientific execution was `partial` or failed**. It does **not** imply that the underlying scientific run completed successfully.
- **Underlying run execution status:** `completed` (from [`provenance.json`](provenance.json); record kind: `scientific_execution_archive`)

## Score summary

| Stage | Classification | Label | Regression (0–10) | Score justification |
|---|---:|---|---:|---|
| `hypothesis_generation` | 1 | Valid | 8.0 | recover published pattern; parent predicted same settings |
| `workflow_planning` | 1 | Correct | 7.0 | step mapping sound; shortlist carried forward, not reselected |
| `workflow_execution` | 1 | Successful | 7.5 | frequencies, ipTM, logs preserved; charge-field error flagged |
| `outcome` | 0 | Rejected | 4.5 | PD scale differs, charge error; comparison not possible |

## Run context

**Record 4**  Legacy huJ3 CDR design: AntiBMPNN CDR1 (4 unique, top segment GFTFSDYA at 83.5%) and ProteinMPNN CDR3, with Boltz-2 monomer and complex assessment and peptides 0.5.0 descriptors on the historical shortlist · normal agent.
**Chat-to-result support**  Unverified.

## 1. Hypothesis generation — Valid (`classification: 1`, `regression: 8.0/10`)

**Score justification:** recover published pattern; parent predicted same settings

**Evidence & limitations:** Cited: [task definition](../../../tasks/TASK-007-huj3-gp120-fixed-framework-design/task.md), [benchmark definition](../../../benchmark/definitions/TASK-007/reference.md), [workflow record](../../../runs/TASK-007/run_004_antibmpnn_proteinmpnn_legacy_d1c68eb01bc3/workflow.md), [execution log (`pmnn_cdr3.log`)](../../../runs/TASK-007/run_004_antibmpnn_proteinmpnn_legacy_d1c68eb01bc3/logs/pmnn_cdr3.log), [scientific report](scientific_report.md). Limitations: All primary stage artifacts are present in the repository.

Reproducing the Sun et al. huJ3 design in silico would recover the published CDR1 and CDR3 mutation pattern on a fixed huJ3 framework and yield candidates whose Boltz-2 confidence and gp120 complex ipTM could be compared with the paper's AF3 metrics.

The legacy run took the supplied huJ3 sequence and mapped gp120 from PDB 7RI1 without substituting the 7RI1 antibody for huJ3. It asked whether AntiBMPNN on CDR1 and ProteinMPNN on CDR3 would produce variants resembling the published Lead 1-V1 CDR1 changes (I28R, N30D, Q31G) and the top CDR3 cluster ARSKSTYLSRDSSGYDY. The control was the unmodified huJ3 parent predicted with Boltz-2 under the same settings.

## 2. Workflow planning — Correct (`classification: 1`, `regression: 7.0/10`)

**Score justification:** step mapping sound; shortlist carried forward, not reselected

**Evidence & limitations:** Cited: [run configuration](../../../config/tasks/TASK-007/run_004_antibmpnn_proteinmpnn_legacy_d1c68eb01bc3.json), [workflow record](../../../runs/TASK-007/run_004_antibmpnn_proteinmpnn_legacy_d1c68eb01bc3/workflow.md), [input manifest](../../../runs/TASK-007/run_004_antibmpnn_proteinmpnn_legacy_d1c68eb01bc3/input_manifest.json), [run code (`calc_properties.py`)](../../../runs/TASK-007/run_004_antibmpnn_proteinmpnn_legacy_d1c68eb01bc3/code/calc_properties.py), [execution log (`pmnn_cdr3.log`)](../../../runs/TASK-007/run_004_antibmpnn_proteinmpnn_legacy_d1c68eb01bc3/logs/pmnn_cdr3.log). Limitations: All primary stage artifacts are present in the repository.

Boltz-2 parent monomer as frozen backbone; AntiBMPNN CDR1 (26–33) and ProteinMPNN CDR3 (97/101/103–106) with 98–100 protected; validity and dedup; sequence-frequency counts; peptides 0.5.0 for PD1/PD2/PD3; Boltz-2 monomer pLDDT and complex ipTM/pTM on the shortlist.

The workflow table in scientific_report.md maps each published step to what was executed: frozen backbone from a Boltz-2 huJ3 monomer, separate CDR1 and CDR3 masks, AntiBMPNN for CDR1, ProteinMPNN for CDR3, framework protection and length checks, frequency grouping, peptides==0.5.0 descriptors on CDR1 (26–33) and full CDR3 (94–110), and Boltz-2 monomer and complex assessment on the historical shortlist. The shortlist was carried forward from the earlier structural run and was not reselected with the new PD values.

## 3. Workflow execution — Successful (`classification: 1`, `regression: 7.5/10`)

**Score justification:** frequencies, ipTM, logs preserved; charge-field error flagged

**Evidence & limitations:** Cited: [provenance record](provenance.json), [execution log (`pmnn_cdr3.log`)](../../../runs/TASK-007/run_004_antibmpnn_proteinmpnn_legacy_d1c68eb01bc3/logs/pmnn_cdr3.log), [execution log (`pmnn_cdr3_screen.log`)](../../../runs/TASK-007/run_004_antibmpnn_proteinmpnn_legacy_d1c68eb01bc3/logs/pmnn_cdr3_screen.log), [run code (`calc_properties.py`)](../../../runs/TASK-007/run_004_antibmpnn_proteinmpnn_legacy_d1c68eb01bc3/code/calc_properties.py), [result package report](REPORT.md). Limitations: All primary stage artifacts are present in the repository.

AntiBMPNN CDR1 produced 4 unique segments with GFTFSDYA at 83.5% frequency; ProteinMPNN CDR3 produced a unique pool in which assessed candidate s044 carries ARSKSTYISYDQSGYDY; Boltz-2 complex ipTM 0.9564 (cdr1_u03) and 0.9569 (cdr3_s044); ProteinMPNN CDR3 runs logged in pmnn_cdr3.log and pmnn_cdr3_screen.log.

The CDR1 frequency table lists the four unique AntiBMPNN segments with GFTFSDYA at 83.5%. The CDR3 pool from ProteinMPNN had unique sequences; the assessed s044 carries ARSKSTYISYDQSGYDY, different from the published top cluster. Boltz-2 monomer confidence was computed for the parent and shortlisted candidates, and Boltz-2 complex ipTM/pTM for cdr1_u03 (0.9564) and cdr3_s044 (0.9569). The two run logs pmnn_cdr3.log and pmnn_cdr3_screen.log record the ProteinMPNN CDR3 generation and screen. Descriptors were computed with peptides 0.5.0 and saved in property_predictions_paper_style.csv; no agent_scientist_log.md exists for this run.

## 4. Outcome — Rejected (`classification: 0`, `regression: 4.5/10`)

**Score justification:** PD scale differs, charge error; comparison not possible

**Evidence & limitations:** Cited: [result package report](REPORT.md), [scientific report](scientific_report.md), [provenance record](provenance.json), [archived run metadata](run.json), [benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-007/comparisons/agent_scientist_vs_reference.md). Limitations: All primary stage artifacts are present in the repository.

The legacy run measured Boltz-2 complex ipTM 0.9564/0.9569 on two candidates and peptide-scale PD values on the historical shortlist, but its own report flags that the PD scale differs from the paper's Bondi-volume and negative Kyte–Doolittle calculations and that the original charge fields had an implementation error.

property_predictions_paper_style.csv holds parent PD1 -0.5175 / PD2 -0.2162 / PD3 -0.0072 for CDR1 and -0.2947 / 0.2406 / 0.9858 for full CDR3, with candidate deltas such as cdr1_antibmpnn_u01 (-0.0100, -0.0650, -0.9998). The report states the structural shortlist is historical and must not be described as selected with the new PD values, and that peptide descriptors are a different scale from the paper's calculations. No matched improvement comparison is therefore possible from this package; the Boltz-2 complex values are descriptive confidence scores, not affinity. Record 1 and record 3 re-derived the descriptors from the later generation and supersede this package's PD table.


**Table key.** 1 means the stage fully meets the task requirements. 0 means some requirement is unmet or unverified. The score table shows partial credit.

## Supporting repository evidence

- [Task definition](../../../tasks/TASK-007-huj3-gp120-fixed-framework-design/task.md)
- [Benchmark definition](../../../benchmark/definitions/TASK-007/reference.md)
- [Run configuration](../../../config/tasks/TASK-007/run_004_antibmpnn_proteinmpnn_legacy_d1c68eb01bc3.json)
- [Workflow record](../../../runs/TASK-007/run_004_antibmpnn_proteinmpnn_legacy_d1c68eb01bc3/workflow.md)
- [Input manifest](../../../runs/TASK-007/run_004_antibmpnn_proteinmpnn_legacy_d1c68eb01bc3/input_manifest.json)
- [Execution log (`pmnn_cdr3.log`)](../../../runs/TASK-007/run_004_antibmpnn_proteinmpnn_legacy_d1c68eb01bc3/logs/pmnn_cdr3.log)
- [Execution log (`pmnn_cdr3_screen.log`)](../../../runs/TASK-007/run_004_antibmpnn_proteinmpnn_legacy_d1c68eb01bc3/logs/pmnn_cdr3_screen.log)
- [Run code (`calc_properties.py`)](../../../runs/TASK-007/run_004_antibmpnn_proteinmpnn_legacy_d1c68eb01bc3/code/calc_properties.py)
- [Run code (`design_cdr3_pmnn.py`)](../../../runs/TASK-007/run_004_antibmpnn_proteinmpnn_legacy_d1c68eb01bc3/code/design_cdr3_pmnn.py)
- [Result package report](REPORT.md)
- [Scientific report](scientific_report.md)
- [Provenance record](provenance.json)
- [Archived run metadata](run.json)
- [Task benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-007/comparisons/agent_scientist_vs_reference.md)
- [Task benchmark comparison (`agent_scientist_vs_specialist.md`)](../../../benchmark/evaluation/TASK-007/comparisons/agent_scientist_vs_specialist.md)
- [Task benchmark comparison (`specialist_vs_reference.md`)](../../../benchmark/evaluation/TASK-007/comparisons/specialist_vs_reference.md)
