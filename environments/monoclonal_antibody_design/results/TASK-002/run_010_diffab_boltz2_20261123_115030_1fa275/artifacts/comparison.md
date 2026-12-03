# PD-L1 / scFv — workflow comparison

Three completed routes provide generation and eligibility records; two provide paired candidate scores. **t002r1_agcdr1_c5**, from the backbone-plus-sequence route, has the strongest candidate ipTM (**0.8383**) and recovers two requested hotspots. The H5 structural reconstruction is reported separately from new-candidate evaluation.

## Completed workflows

| Run | Route | Returned designs | Evaluated / eligible |
| --- | --- | --- | --- |
| run_001_antibmpnn_sequence_only | Sequence-only | 8 paired designs + recombination record | 5 evaluated |
| run_002_rf_antibody | RF-Antibody | 16 VH-only returns | 0 paired-eligible |
| run_003_agcdr_antibmpnn | Backbone + sequence | 8 candidates | 8 evaluated |

## Cross-workflow summary

| Run | Evaluated | ipTM range ↑ | pLDDT range (0–1) | Hotspot-positive | Highest-ipTM candidate |
| --- | --- | --- | --- | --- | --- |
| run_001_antibmpnn_sequence_only | 5 | 0.2809–0.4559 | 0.8885–0.9304 | 0/5 | t002r1_bmpnn_02 |
| run_003_agcdr_antibmpnn | 8 | 0.3669–0.8383 | 0.8516–0.9083 | 5/8 | t002r1_agcdr1_c5 |

## Evaluated candidates

| Candidate | Route | ipTM ↑ | pLDDT | Epitope coverage | Hotspots recovered |
| --- | --- | --- | --- | --- | --- |
| t002r1_agcdr1_c5 | Backbone + sequence | 0.8383 | 0.8705 | 0.500 | 2 |
| t002r1_agcdr1_c2 | Backbone + sequence | 0.7458 | 0.8545 | 0.536 | 1 |
| t002r1_agcdr1_c1 | Backbone + sequence | 0.5429 | 0.8667 | 0.571 | 1 |
| t002r1_agcdr1_c4 | Backbone + sequence | 0.5379 | 0.8516 | 0.607 | 2 |
| t002r1_agcdr1_c0 | Backbone + sequence | 0.5292 | 0.8818 | 0.536 | 1 |
| t002r1_agcdr1_c6 | Backbone + sequence | 0.4625 | 0.8525 | 0.500 | 0 |
| t002r1_bmpnn_02 | Sequence-only | 0.4559 | 0.8980 | 0.536 | 0 |
| t002r1_bmpnn_03 | Sequence-only | 0.4427 | 0.8885 | 0.357 | 0 |
| t002r1_agcdr1_c3 | Backbone + sequence | 0.3751 | 0.8711 | 0.464 | 0 |
| t002r1_agcdr1_c7 | Backbone + sequence | 0.3669 | 0.9083 | 0.357 | 0 |
| t002r1_bmpnn_00 | Sequence-only | 0.3213 | 0.8924 | 0.429 | 0 |
| t002r1_bmpnn_01 | Sequence-only | 0.3195 | 0.9304 | 0.000 | 0 |
| t002r1_bmpnn_recomb23 | Sequence-only | 0.2809 | 0.9240 | 0.000 | 0 |

## H5 reference reconstruction

| Calculated endpoint | Published H5 AF3 | Saved H5 Boltz2 | Difference |
| --- | --- | --- | --- |
| Global Cα RMSD ↓ | 1.25 Å | 2.05 Å | +0.80 Å |

The saved H5 reconstruction has ipTM **0.9265**, pLDDT **0.921** and interface-residue recovery **21/23 (91.3%)**. Its CDR RMSDs are H1/H2/H3 = 1.21/2.12/3.72 Å and L1/L2/L3 = 1.79/0.86/3.08 Å.

## Benchmark interpretation

The backbone-plus-sequence route improves the candidate ipTM maximum by **0.3824** over sequence-only (0.8383 versus 0.4559), and five of its eight evaluated candidates recover at least one requested hotspot. This supports that route within the recorded local screen. The strongest candidate confidence is below the H5 reconstruction control, and the saved H5 RMSD is 0.80 Å above the published AF3 result. These are distinct comparisons: the published RMSD benchmarks H5 reconstruction, while route selection uses the calculated candidate confidence and hotspot evidence.

## Results figures

![Calculated candidate and workflow comparison](figures/results_comparison.png)

**Results chart.** The left panel compares candidate confidence across the sequence-only and backbone-plus-sequence routes. The right panel compares H5 reconstruction RMSD between the published AF3 result and the saved Boltz2 reconstruction. Candidate confidence and H5 reconstruction accuracy are separate endpoints.

![Executed workflow steps](figures/workflow_results.png)

**Workflow diagram.** The three lanes show the completed routes and where each reaches candidate prediction or paired-chain eligibility assessment. The figure preserves the distinction between returned designs and evaluated paired candidates.

## Saved evidence

[H5 control metrics](../../../src/task_002_pdl1_epitope_targeted_scfv_design/run_001_antibmpnn_sequence_only/inputs/controls/h5/metrics.csv) · [run_001_antibmpnn_sequence_only: metrics](../../../results/task_002_pdl1_epitope_targeted_scfv_design/run_001_antibmpnn_sequence_only/metrics.csv) · [run_001_antibmpnn_sequence_only: shortlist](../../../results/task_002_pdl1_epitope_targeted_scfv_design/run_001_antibmpnn_sequence_only/shortlist.csv) · [run_001_antibmpnn_sequence_only: report](../../../results/task_002_pdl1_epitope_targeted_scfv_design/run_001_antibmpnn_sequence_only/report.md) · [run_002_rf_antibody: shortlist](../../../results/task_002_pdl1_epitope_targeted_scfv_design/run_002_rf_antibody/shortlist.csv) · [run_002_rf_antibody: report](../../../results/task_002_pdl1_epitope_targeted_scfv_design/run_002_rf_antibody/report.md) · [run_003_agcdr_antibmpnn: metrics](../../../results/task_002_pdl1_epitope_targeted_scfv_design/run_003_agcdr_antibmpnn/metrics.csv) · [run_003_agcdr_antibmpnn: shortlist](../../../results/task_002_pdl1_epitope_targeted_scfv_design/run_003_agcdr_antibmpnn/shortlist.csv) · [run_003_agcdr_antibmpnn: report](../../../results/task_002_pdl1_epitope_targeted_scfv_design/run_003_agcdr_antibmpnn/report.md). [Published reference](reference.md).

## run_004_diffab_codesign_local — DiffAb all-CDR codesign, parent-faithful assembly, local Boltz-2 matched evaluation
| Run | Route | Returned designs | Evaluated / eligible |
| --- | --- | --- | --- |
| run_004_diffab_codesign_local | Backbone+sequence codesign (DiffAb, local) | 16 paired scFv designs | 16 evaluated; 4 eligible |
| Candidate | Route | ipTM ↑ | pLDDT | Epitope coverage | Hotspots recovered |
| --- | --- | --- | --- | --- | --- |
| t002r4_diffab_11 | DiffAb codesign (local) | 0.8796 | 0.9140 | 0.667 | 4 |
| t002r4_diffab_00 | DiffAb codesign (local) | 0.8713 | 0.8997 | 0.833 | 5 |
| t002r4_diffab_12 | DiffAb codesign (local) | 0.8549 | 0.9212 | 0.167 | 1 |
| t002r4_diffab_09 | DiffAb codesign (local) | 0.7928 | 0.9223 | 0.667 | 4 |
| t002r4_diffab_06 | DiffAb codesign (local) | 0.7765 | 0.9064 | 0.667 | 4 |
| t002r4_diffab_08 | DiffAb codesign (local) | 0.7674 | 0.9293 | 0.833 | 5 |
| t002r4_diffab_14 | DiffAb codesign (local) | 0.7639 | 0.9250 | 0.333 | 2 |
| t002r4_diffab_15 | DiffAb codesign (local) | 0.7431 | 0.9324 | 0.833 | 5 |
| t002r4_diffab_03 | DiffAb codesign (local) | 0.7264 | 0.9187 | 0.833 | 5 |
| t002r4_diffab_02 | DiffAb codesign (local) | 0.7052 | 0.9150 | 0.0 | 0 |
| t002r4_diffab_05 | DiffAb codesign (local) | 0.6800 | 0.9124 | 0.833 | 5 |
| t002r4_diffab_01 | DiffAb codesign (local) | 0.6727 | 0.9221 | 0.0 | 0 |
| t002r4_diffab_10 | DiffAb codesign (local) | 0.6701 | 0.9182 | 0.833 | 5 |
| t002r4_diffab_04 | DiffAb codesign (local) | 0.6598 | 0.9325 | 0.667 | 4 |
| t002r4_diffab_13 | DiffAb codesign (local) | 0.6578 | 0.9429 | 0.833 | 5 |
| t002r4_diffab_07 | DiffAb codesign (local) | 0.6188 | 0.9264 | 0.0 | 0 |
| parent_control | unedited parent (control) | 0.6644 | 0.9278 | 0.5 | 3 |

Interpretation: the DiffAb codesign route raises the candidate ipTM maximum to **0.8796** (t002r4_diffab_11; 0.8713 for t002r4_diffab_00 with 5/5 requested hotspots) against the parent control 0.6644 under the same frozen convention, and 7/16 candidates recover all five requested hotspots. This extends the backbone-plus-sequence evidence of run_003 with a distinct tool family (DiffAb codesign vs agcdr_diff+AntiBMPNN) at larger sample (16 vs 8). Differences to run_003's numbers are not directly comparable per-candidate: generation family, sample and convention details differ; both are Boltz-2 split-convention screens on the same placed-pose anchor. Candidate confidence remains below the H5 reconstruction control and is a distinct endpoint. The H5 reconstruction itself is REUSED protocol-P1 evidence (2.05 A vs published AF3 1.25 A; predictor change, not candidate quality). Interface similarity IS stays unavailable (study iAlign implementation not accessible); CDR identity to H5 (0.0–6.5%) is comparator-only and not the study's database-wide novelty.

![run_004 results](figures/run004_results.png)

**run_004 chart.** Left: Boltz-2 ipTM per candidate (dashed line: 0.75 eligibility threshold; blue: hotspot recovery >=3; orange: parent control). Right: requested-epitope hotspot recovery (A37/A39/A41/A96/A98). Single-predictor evidence under the frozen split convention; not structural accuracy vs H5.
