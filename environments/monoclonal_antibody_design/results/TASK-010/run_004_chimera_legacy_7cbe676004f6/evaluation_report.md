# Evaluation report — TASK-010 / run_004_chimera_legacy_7cbe676004f6

- **Task ID:** `TASK-010` (`task_010_chimera_epitope_conditioned_cdr_design`)
- **Run ID:** `run_004_chimera_legacy_7cbe676004f6`
- **Machine-readable record:** [`evaluation.json`](evaluation.json)
- **Evaluation method:** `AI` (rubric-grounded AI scoring from archived repository evidence)
- **Evaluator:** `Nagajyothi12345`
- **Evaluation status:** `completed` — means all four stages were assessed from available repository evidence (no `null` stage scores), **even when the underlying scientific execution was `partial` or failed**. It does **not** imply that the underlying scientific run completed successfully.
- **Underlying run execution status:** `completed` (from [`provenance.json`](provenance.json); record kind: `scientific_execution_archive`)

## Score summary

| Stage | Classification | Label | Regression (0–10) | Score justification |
|---|---:|---|---:|---|
| `hypothesis_generation` | 0 | Invalid | 3.0 | not the canakinumab/IL-1β case; unrelated system |
| `workflow_planning` | 0 | Incorrect | 4.0 | ranking rule documented after generation, not preregistered |
| `workflow_execution` | 1 | Successful | 5.0 | work completed but no thresholds; clash outliers unrepaired |
| `outcome` | 1 | Accepted | 4.5 | two rows not comparable; checksums and provenance files missing |

## Run context

**Record 2**  Legacy CHIMERA/TROP-2 package archived under the Task 10 label: local RAAD H3 model trained 20 epochs and evaluated on 292 complexes (AAR 0.368 ± 0.131), then AntiBMPNN 100 samples → 70 unique → 5 modelled TROP-2 candidates with 0/20 native H3 pairs recovered · historical package.
**Chat-to-result support**  Unverified.

## 1. Hypothesis generation — Invalid (`classification: 0`, `regression: 3.0/10`)

**Score justification:** not the canakinumab/IL-1β case; unrelated system

**Evidence & limitations:** Cited: [task definition](../../../tasks/TASK-010-chimera-epitope-conditioned-cdr-design/task.md), [benchmark definition](../../../benchmark/definitions/TASK-010/reference.md), [workflow record](../../../runs/TASK-010/run_004_chimera_legacy_7cbe676004f6/workflow.md), [scientific report](scientific_report.md). Limitations: All primary stage artifacts are present in the repository.

A locally trained RAAD H3 model could reproduce the published CHIMERA-Bench RAAD H3 whole-split numbers on the 292 epitope-group test complexes, and AntiBMPNN H3 designs on a predicted TROP-2 (9pi9_C_D_F) context would recover native H3 contacts and a plausible interface.

This package was produced under an earlier Task 008 CHIMERA/TROP-2 label and archived under Task 10; it is not the ACVR2B task and not the canakinumab/IL-1β case. The native H3 reference was ARGGFGSSYWYFDV at sequential VH positions 97–110 (14 residues, not IMGT labels). The expected outcome was a benchmark-level RAAD reproduction plus a five-candidate TROP-2 panel with native-reference H3 and interface recovery.

## 2. Workflow planning — Incorrect (`classification: 0`, `regression: 4.0/10`)

**Score justification:** ranking rule documented after generation, not preregistered

**Evidence & limitations:** Cited: [run configuration](../../../config/tasks/TASK-010/run_004_chimera_legacy_7cbe676004f6.json), [workflow record](../../../runs/TASK-010/run_004_chimera_legacy_7cbe676004f6/workflow.md), [input manifest](../../../runs/TASK-010/run_004_chimera_legacy_7cbe676004f6/input_manifest.json). Limitations: no `runs/.../code/` scripts retained.

Train a local CPU RAAD H3 model (20 epochs, best checkpoint epoch 18); greedy H3 design for each of 292 test complexes with predicted H3 coordinates evaluated in native-framework context; AntiBMPNN 100 samples on the 9pi9 reference; rank by ascending generator score with sample number as tie-break; model the top five as VH/VL/TROP-2 three-chain complexes; evaluate H3 AAR, 4.5 Å heavy-atom contact AAR, self-aligned H3 Cα RMSD, 8 Å Cα native-pair recovery, epitope F1 and standard DockQ 2.1.3; measure MolProbity clashscore and outliers.

The ranking rule was documented after generation, and the five-candidate subset was recorded after reference evaluation of rank 2, so neither was preregistered. The other 65 unique pairs were never modelled. Generator conditioning used an existing predicted structural context rather than a guaranteed native antigen pose.

## 3. Workflow execution — Successful (`classification: 1`, `regression: 5.0/10`)

**Score justification:** work completed but no thresholds; clash outliers unrepaired

**Evidence & limitations:** Cited: [provenance record](provenance.json), [result package report](REPORT.md). Limitations: no execution logs retained in `runs/.../logs/`.

The RAAD model gave AAR 0.368 ± 0.131, H3 Cα RMSD 1.976 ± 0.829 Å and TM 0.200 ± 0.119 across 292 cases; AntiBMPNN 100 samples yielded 70 unique pairs and 30 duplicates; five candidates were modelled and scored; every candidate recovered 0/20 native H3 Cα pairs and contact AAR ≤ 0.167; MolProbity clashscores were 50.67, 38.85, 51.52, 32.24 and 44.47.

Rank 1 (sample 36, H3 ARSGPYGGAGPFDF) scored H3 AAR 0.357, 4.5 Å contact AAR 0.167, H3 Cα RMSD 3.192 Å, epitope F1 0.00 and VH–antigen DockQ 0.009. Ranks 2, 3 and 5 scored AAR 0.286 with zero contact AAR; rank 4 (sample 57) reached epitope F1 0.25 and VH–antigen DockQ 0.020 while still recovering 0/20 native pairs. The geometry review counted H3-touching outliers: 6–10 bond, 7–14 angle and 23–98 clash records per structure, with rank 3 carrying 98 clash records touching H3 (A:102 ×40, A:101 ×23, A:103 ×21). No pass/fail thresholds or repairs were applied.

## 4. Outcome — Accepted (`classification: 1`, `regression: 4.5/10`)

**Score justification:** two rows not comparable; checksums and provenance files missing

**Evidence & limitations:** Cited: [result package report](REPORT.md), [scientific report](scientific_report.md), [provenance record](provenance.json), [shortlist](shortlist.csv), [candidates table](candidates.csv), [metrics table](metrics.csv), [benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-010/comparisons/agent_scientist_vs_reference.md). Limitations: All primary stage artifacts are present in the repository.

The 292-case RAAD evaluation landed within the published spread (AAR 0.3685 vs 0.38 ± 0.13; RMSD 1.9761 vs 1.95 ± 0.87; TM 0.1998 vs 0.21 ± 0.13; DockQ proxy 0.6451 vs 0.64 ± 0.21), but CAAR 0.195 used 8 Å Cα contacts rather than the paper's 4.5 Å heavy-atom mask and the 3.369 PPL used generated-argmax tokens rather than native targets (native-target PPL recomputed as 9.045 ± 4.294), so those two rows are not directly comparable.

The TROP-2 panel was a measured negative: 0/20 native H3 pairs recovered for all five candidates, contact AAR ≤ 0.167, VH–antigen DockQ ≤ 0.020 and clashscores 32–52 without repair. Disulfide integrity was not separately established, and the returned archives lack independent input-coordinate checksums. The package contains no matched_reference_finding.json or base_vs_specialist.json, and no native chat is attributable to this record.

## Supporting repository evidence

- [Task definition](../../../tasks/TASK-010-chimera-epitope-conditioned-cdr-design/task.md)
- [Benchmark definition](../../../benchmark/definitions/TASK-010/reference.md)
- [Run configuration](../../../config/tasks/TASK-010/run_004_chimera_legacy_7cbe676004f6.json)
- [Workflow record](../../../runs/TASK-010/run_004_chimera_legacy_7cbe676004f6/workflow.md)
- [Input manifest](../../../runs/TASK-010/run_004_chimera_legacy_7cbe676004f6/input_manifest.json)
- [Result package report](REPORT.md)
- [Scientific report](scientific_report.md)
- [Provenance record](provenance.json)
- [Shortlist](shortlist.csv)
- [Candidates table](candidates.csv)
- [Metrics table](metrics.csv)
- [Benchmark comparison](benchmark_comparison.csv)
- [Archived run metadata](run.json)
- [Task benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-010/comparisons/agent_scientist_vs_reference.md)
- [Task benchmark comparison (`agent_scientist_vs_specialist.md`)](../../../benchmark/evaluation/TASK-010/comparisons/agent_scientist_vs_specialist.md)
- [Task benchmark comparison (`specialist_vs_reference.md`)](../../../benchmark/evaluation/TASK-010/comparisons/specialist_vs_reference.md)
