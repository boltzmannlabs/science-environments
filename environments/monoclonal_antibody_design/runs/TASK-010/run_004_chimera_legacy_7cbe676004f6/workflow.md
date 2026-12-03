# TROP-2 chimera epitope-conditioned CDR design

**Task:** `TASK-010`  
**Run:** `run_004_chimera_legacy_7cbe676004f6`  
**Status:** completed

## Inputs and constraints

Human TROP-2 reference complex `9pi9` (antigen chain F; antibody VH chain C, VL chain D). Only HCDR3 is redesigned: sequential VH positions 97–110 (14 residues), native `ARGGFGSSYWYFDV`. Framework and VL sequences remain fixed. The generator was conditioned on an existing predicted structural context, which did not recover native H3 contact pairs (not a guaranteed native antigen pose). Generated samples are sequences only in this package; structures and runnable workflow code are excluded.

## Workflow steps

| Step | Tool and settings | Recorded result |
| --- | --- | --- |
| Train RAAD H3 benchmark model | RAAD, CPU, 20 epochs, greedy one-design per complex | Best checkpoint epoch 18 |
| RAAD benchmark evaluation | 292 epitope-group test complexes, predicted H3 in native-framework context | AAR 0.368 ± 0.131; Cα RMSD 1.976 ± 0.829 Å; TM 0.200 ± 0.119 |
| AntiBMPNN H3 generation | 100 samples, nonduplicate generator-score ranking (ascending score, sample-number tie-break) | 70 unique VH/VL pairs |
| Multimer structure prediction | AlphaFold2-multimer/ColabFold, three-chain VH/VL/TROP-2, top unrelaxed model per candidate | 5 candidates modeled |
| Reference and interface assessment | Native-reference H3 AAR, 4.5 Å heavy-atom contact AAR, H3 RMSD, epitope F1, standard DockQ 2.1.3 | Rank 1: AAR 0.357, 4.5 Å contact AAR 0.167, RMSD 3.192 Å, DockQ 0.009 |
| Geometry validation | MolProbity, measurement-only, all five unrelaxed structures | Clashscores 50.67 / 38.85 / 51.52 / 32.24 / 44.47 (ranks 1–5) |

## Measurements and outcome

Benchmark comparison against CHIMERA-Bench Table 3 (292 complexes) is saved in `benchmark_comparison.csv`; the five-candidate table and limitations are in the run report. All five modeled shortlist candidates recovered 0/20 exact native H3–antigen contact pairs. No experimental affinity measurement was performed.

See the [completed report](../../../results/TASK-010/run_004_chimera_legacy_7cbe676004f6/scientific_report.md) and [task benchmark](../../../benchmark/definitions/TASK-010/reference.md) for numerical tables and comparator definitions.

## Execution evidence

- [Run index](../../../results/TASK-010/run_004_chimera_legacy_7cbe676004f6/run.json)
- [Candidate inventory](../../../results/TASK-010/run_004_chimera_legacy_7cbe676004f6/candidates.csv)
- [Five-candidate metrics](../../../results/TASK-010/run_004_chimera_legacy_7cbe676004f6/metrics.csv)
- [Geometry review](../../../results/TASK-010/run_004_chimera_legacy_7cbe676004f6/geometry_review.md)
- [Source checksums](../../../results/TASK-010/run_004_chimera_legacy_7cbe676004f6/sha256_manifest.json)
