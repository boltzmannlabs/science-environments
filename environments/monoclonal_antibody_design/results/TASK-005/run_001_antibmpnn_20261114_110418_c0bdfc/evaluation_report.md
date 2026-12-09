# Evaluation report — TASK-005 / run_001_antibmpnn_20261114_110418_c0bdfc

- **Task ID:** `TASK-005` (`task_005_gal3bp_glycan_aware_interface_refinement`)
- **Run ID:** `run_001_antibmpnn_20261114_110418_c0bdfc`
- **Machine-readable record:** [`evaluation.json`](evaluation.json)
- **Evaluation method:** `AI` (rubric-grounded AI scoring from archived repository evidence)
- **Evaluator:** `Nagajyothi12345`
- **Evaluation status:** `completed` — means all four stages were assessed from available repository evidence (no `null` stage scores), **even when the underlying scientific execution was `partial` or failed**. It does **not** imply that the underlying scientific run completed successfully.
- **Underlying run execution status:** `completed` (from [`provenance.json`](provenance.json); record kind: `scientific_execution_archive`)

## Score summary

| Stage | Classification | Label | Regression (0–10) | Score justification |
|---|---:|---|---:|---|
| `hypothesis_generation` | 1 | Valid | 9.0 | ipTM above reference 0.32, occlusion below 245.3 pre-decided |
| `workflow_planning` | 1 | Correct | 8.0 | four-stage route matches hypothesis; sequence verification, no fallbacks |
| `workflow_execution` | 1 | Successful | 8.5 | 20 samples, 19 unique, all endpoints measured, verification confirmed |
| `outcome` | 1 | Accepted | 7.5 | ipTM/occlusion gains evidenced; persistence and Mut1 unresolved |

## Run context

**Record 1**  Completed normal-agent evaluation · normal agent.
**Chat-to-result support**  Yes · record 6.

## 1. Hypothesis generation — Valid (`classification: 1`, `regression: 9.0/10`)

**Score justification:** ipTM above reference 0.32, occlusion below 245.3 pre-decided

**Evidence & limitations:** Cited: [task definition](../../../tasks/TASK-005-gal3bp-glycan-aware-interface-refinement/task.md), [benchmark definition](../../../benchmark/definitions/TASK-005/reference.md), [workflow record](../../../runs/TASK-005/run_001_antibmpnn_20261114_110418_c0bdfc/workflow.md), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-005/run_001_antibmpnn_20261114_110418_c0bdfc/logs/agent_scientist_log.md), [scientific report](scientific_report.md). Limitations: All primary stage artifacts are present in the repository.

AntiBMPNN CDR redesign of the BDBV-43-derived Fv was expected to produce candidates whose Boltz2/AF2-Multimer rank-1 ipTM exceeds the matched reference on the mature Gal-3BP construct while reducing modeled glycan occlusion.

The task is the glycan-aware Gal-3BP (LGALS3BP, Q08380) interface refinement benchmarked against Costa et al. (Comput Biol Med 204, 2026): BDBV-43 is a computational starting scaffold (an Ebola GP binder, not an established Gal-3BP binder), the epitope is E1 in the BACK domain, and Mut1 (L58D/Y91D) is the published design. The hypothesis was that fixed-backbone AntiBMPNN CDR redesign of the PDB 7KEW BDBV-43 Fv on the reference complex with mature Gal-3BP would yield candidates with higher rank-1 ipTM than the reference (0.32) and lower simplified glycan occlusion (reference 245.3 A2) with zero glycan clashes. The study's reference complex, Mut1 sequence and E1 mapping could not be verified from released inputs, so the comparison was reference-anchored rather than a paper reproduction.

## 2. Workflow planning — Correct (`classification: 1`, `regression: 8.0/10`)

**Score justification:** four-stage route matches hypothesis; sequence verification, no fallbacks

**Evidence & limitations:** Cited: [run configuration](../../../config/tasks/TASK-005/run_001_antibmpnn_20261114_110418_c0bdfc.json), [workflow record](../../../runs/TASK-005/run_001_antibmpnn_20261114_110418_c0bdfc/workflow.md), [input manifest](../../../runs/TASK-005/run_001_antibmpnn_20261114_110418_c0bdfc/input_manifest.json), [run code (`build_metrics_json.py`)](../../../runs/TASK-005/run_001_antibmpnn_20261114_110418_c0bdfc/code/build_metrics_json.py), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-005/run_001_antibmpnn_20261114_110418_c0bdfc/logs/agent_scientist_log.md). Limitations: All primary stage artifacts are present in the repository.

The workflow was AntiBMPNN generation on the prepared reference complex, deduplication, a three-candidate matched evaluation with AF2-Multimer, Prodigy and interface chemistry, a simplified glycan occlusion model, and a five-model persistence analysis.

Stage 1 prepared the input from PDB 7KEW chains G (VH, 112 aa) and J (VL, 106 aa; CDR-H3 ARDEIIGADS, IGHV1-69) with the mature Gal-3BP construct and ran reference predictions with Boltz2 and AF2-Multimer. Stage 2 ran AntiBMPNN on Boltzmann for 20 samples and deduplicated to 19 candidate sequences. Stage 3 selected three candidates (G3BPD-14, 04, 17) for matched AF2-Multimer prediction, Prodigy scoring and interface evaluation, and verified the downloaded models against the submitted designs by sequence. Stage 4 computed heavy-atom contacts, hydrogen bonds, salt bridges, simplified glycan occlusion over the stated BACK-region window with N344 context, and contact persistence plus interface RMSD across five-model ensembles, writing candidates.csv, shortlist.csv, sequences.fasta, metrics.csv and structures.

## 3. Workflow execution — Successful (`classification: 1`, `regression: 8.5/10`)

**Score justification:** 20 samples, 19 unique, all endpoints measured, verification confirmed

**Evidence & limitations:** Cited: [provenance record](provenance.json), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-005/run_001_antibmpnn_20261114_110418_c0bdfc/logs/agent_scientist_log.md), [execution log (`execution_summary.md`)](../../../runs/TASK-005/run_001_antibmpnn_20261114_110418_c0bdfc/logs/execution_summary.md), [run code (`build_metrics_json.py`)](../../../runs/TASK-005/run_001_antibmpnn_20261114_110418_c0bdfc/code/build_metrics_json.py), [result package report](REPORT.md). Limitations: All primary stage artifacts are present in the repository.

AntiBMPNN returned 20 samples (19 unique) and three candidates were evaluated: G3BPD-14 reached rank-1 ipTM 0.68 versus 0.32 for the reference, with zero glycan clashes and no persistent contact pairs.

The three evaluated candidates scored rank-1 ipTM 0.68 (G3BPD-14), 0.66 (G3BPD-04) and 0.56 (G3BPD-17) against the reference 0.32; Prodigy predicted dG was -8.7, -8.7 and -8.6 kcal/mol against the reference -9.2, heavy-atom contacts 512, 608 and 665 against 1387, H-bonds 5, 5 and 6 against 9, and salt bridges 0, 0 and 2 against 0. Simplified glycan occlusion was 222.2, 217.2 and 217.5 A2 against the reference 245.3 with 0 clashes on every arm. Contact persistence was 0/6, 0/7 and 0/2 (no rank-1 CA contact pair retained in at least three of five models) and interface RMSD ranged 6.12 to 45.30 A. Sequence verification confirmed the downloaded models matched the submitted designs.

## 4. Outcome — Accepted (`classification: 1`, `regression: 7.5/10`)

**Score justification:** ipTM/occlusion gains evidenced; persistence and Mut1 unresolved

**Evidence & limitations:** Cited: [result package report](REPORT.md), [scientific report](scientific_report.md), [provenance record](provenance.json), [shortlist](shortlist.csv), [candidates table](candidates.csv), [metrics table](metrics.csv), [benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-005/comparisons/agent_scientist_vs_reference.md). Limitations: All primary stage artifacts are present in the repository.

The route delivered 19 candidates with the three evaluated reaching ipTM 0.56 to 0.68 above the reference 0.32 and lower glycan occlusion than 245.3 A2, but zero persistent contacts across five-model ensembles.

The recorded outcome was a 19-sequence library and a three-candidate panel: G3BPD-14 at ipTM 0.68, dG -8.7 kcal/mol, occlusion 222.2 A2, persistence 0/6 and interface RMSD 6.12 to 41.83 A; G3BPD-04 at 0.66, -8.7, 217.2 A2, 0/7 and 6.22 to 45.30 A; G3BPD-17 at 0.56, -8.6, 217.5 A2, 0/2 and 11.34 to 37.31 A. Prodigy energies were slightly less favourable than the reference -9.2. The report keeps each confidence, energy, occlusion and ensemble endpoint under its own definition and places the screen beside the IgDesign route. Not established: any reproduction of the paper's Mut1 numbers (NEEDS_INPUT on the study complex, sequences and E1 mapping), affinity (ipTM is confidence, Prodigy is prediction), and why no contact pair persisted across the ensemble.

## Supporting repository evidence

- [Task definition](../../../tasks/TASK-005-gal3bp-glycan-aware-interface-refinement/task.md)
- [Benchmark definition](../../../benchmark/definitions/TASK-005/reference.md)
- [Run configuration](../../../config/tasks/TASK-005/run_001_antibmpnn_20261114_110418_c0bdfc.json)
- [Workflow record](../../../runs/TASK-005/run_001_antibmpnn_20261114_110418_c0bdfc/workflow.md)
- [Input manifest](../../../runs/TASK-005/run_001_antibmpnn_20261114_110418_c0bdfc/input_manifest.json)
- [Execution log (`agent_scientist_log.md`)](../../../runs/TASK-005/run_001_antibmpnn_20261114_110418_c0bdfc/logs/agent_scientist_log.md)
- [Execution log (`execution_summary.md`)](../../../runs/TASK-005/run_001_antibmpnn_20261114_110418_c0bdfc/logs/execution_summary.md)
- [Run code (`build_metrics_json.py`)](../../../runs/TASK-005/run_001_antibmpnn_20261114_110418_c0bdfc/code/build_metrics_json.py)
- [Run code (`build_payloads.py`)](../../../runs/TASK-005/run_001_antibmpnn_20261114_110418_c0bdfc/code/build_payloads.py)
- [Run code (`gal3bp_w1_ref_complex/assemble_ternary.py`)](../../../runs/TASK-005/run_001_antibmpnn_20261114_110418_c0bdfc/code/gal3bp_w1_ref_complex/assemble_ternary.py)
- [Run code (`gal3bp_w1_ref_complex/interface_map.py`)](../../../runs/TASK-005/run_001_antibmpnn_20261114_110418_c0bdfc/code/gal3bp_w1_ref_complex/interface_map.py)
- [Run code (`gal3bp_w2_cdr_design/build_payloads.py`)](../../../runs/TASK-005/run_001_antibmpnn_20261114_110418_c0bdfc/code/gal3bp_w2_cdr_design/build_payloads.py)
- [Run code (`gal3bp_w3_candidate_eval/candidate_persistence.py`)](../../../runs/TASK-005/run_001_antibmpnn_20261114_110418_c0bdfc/code/gal3bp_w3_candidate_eval/candidate_persistence.py)
- [Result package report](REPORT.md)
- [Scientific report](scientific_report.md)
- [Provenance record](provenance.json)
- [Shortlist](shortlist.csv)
- [Candidates table](candidates.csv)
- [Metrics table](metrics.csv)
- [Benchmark comparison](benchmark_comparison.csv)
- [Archived run metadata](run.json)
- [Task benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-005/comparisons/agent_scientist_vs_reference.md)
- [Task benchmark comparison (`agent_scientist_vs_specialist.md`)](../../../benchmark/evaluation/TASK-005/comparisons/agent_scientist_vs_specialist.md)
- [Task benchmark comparison (`specialist_vs_reference.md`)](../../../benchmark/evaluation/TASK-005/comparisons/specialist_vs_reference.md)
