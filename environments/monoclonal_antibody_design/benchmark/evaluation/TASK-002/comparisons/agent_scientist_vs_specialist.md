# Task 2: Agent Scientist vs antibody specialist — pdl1 epitope targeted scfv design

[Agent Scientist vs reference](agent_scientist_vs_reference.md) · [Antibody specialist vs reference](specialist_vs_reference.md) · [Agent Scientist vs antibody specialist](agent_scientist_vs_specialist.md)

[Published reference and metric definitions](../../../definitions/TASK-002/reference.md).

## Specialist result highlight

**t002r4_diffab_11**: Boltz2 ipTM **0.8796** versus matched control 0.6644 0-1 — **32.39% favorable score change**. Boltz2 candidate versus unmodified parent, same local scoring protocol.

## All scientific runs

| Run / evidence record | Mode | Recorded status | Evidence type | Files |
|---|---|---|---|---|
| run_001_antibmpnn_20261114_110304_1c10da | Agent Scientist | completed | scientific record | [config](../../../../config/tasks/TASK-002/run_001_antibmpnn_20261114_110304_1c10da.json) · [results](../../../../results/TASK-002/run_001_antibmpnn_20261114_110304_1c10da/REPORT.md) |
| run_002_rfantibody_20261114_110304_1c10da | Agent Scientist | completed | scientific record | [config](../../../../config/tasks/TASK-002/run_002_rfantibody_20261114_110304_1c10da.json) · [results](../../../../results/TASK-002/run_002_rfantibody_20261114_110304_1c10da/REPORT.md) |
| run_003_agcdr_antibmpnn_20261114_110304_1c10da | Agent Scientist | completed | scientific record | [config](../../../../config/tasks/TASK-002/run_003_agcdr_antibmpnn_20261114_110304_1c10da.json) · [results](../../../../results/TASK-002/run_003_agcdr_antibmpnn_20261114_110304_1c10da/REPORT.md) |
| run_004_diffab_legacy_4907b555ae5a | specialist | completed | scientific record | [config](../../../../config/tasks/TASK-002/run_004_diffab_legacy_4907b555ae5a.json) · [results](../../../../results/TASK-002/run_004_diffab_legacy_4907b555ae5a/REPORT.md) |
| run_005_diffab_boltz2_20261123_115030_1fa275 | specialist | completed | scientific record | [config](../../../../config/tasks/TASK-002/run_005_diffab_boltz2_20261123_115030_1fa275.json) · [results](../../../../results/TASK-002/run_005_diffab_boltz2_20261123_115030_1fa275/REPORT.md) |

## Linked chat evidence

| Run / evidence record | Mode | Recorded status | Evidence type | Files |
|---|---|---|---|---|
| run_006_rfdiffusion_boltz2_20261110_130538_d1f299 | Agent Scientist | partial | chat: task2 | [config](../../../../config/tasks/TASK-002/run_006_rfdiffusion_boltz2_20261110_130538_d1f299.json) · [results](../../../../results/TASK-002/run_006_rfdiffusion_boltz2_20261110_130538_d1f299/REPORT.md) |
| run_007_antibmpnn_agcdr_20261114_110304_1c10da | Agent Scientist | partial | chat: task2_1 | [config](../../../../config/tasks/TASK-002/run_007_antibmpnn_agcdr_20261114_110304_1c10da.json) · [results](../../../../results/TASK-002/run_007_antibmpnn_agcdr_20261114_110304_1c10da/REPORT.md) |
| run_008_antibmpnn_protenix_20261119_163919_22a739 | specialist | partial | chat: task2_1_subagent | [config](../../../../config/tasks/TASK-002/run_008_antibmpnn_protenix_20261119_163919_22a739.json) · [results](../../../../results/TASK-002/run_008_antibmpnn_protenix_20261119_163919_22a739/REPORT.md) |
| run_009_protenix_20261120_065014_f7f164 | specialist | partial | chat: task2_1_subagent_v2 | [config](../../../../config/tasks/TASK-002/run_009_protenix_20261120_065014_f7f164.json) · [results](../../../../results/TASK-002/run_009_protenix_20261120_065014_f7f164/REPORT.md) |
| run_010_diffab_boltz2_20261123_115030_1fa275 | specialist | partial | chat: task2_subagent | [config](../../../../config/tasks/TASK-002/run_010_diffab_boltz2_20261123_115030_1fa275.json) · [results](../../../../results/TASK-002/run_010_diffab_boltz2_20261123_115030_1fa275/REPORT.md) |

## How to read the comparison

Use the two reference reports above for candidate tables, score direction, matched controls and complete workflow coverage. Agent modes are shown side by side; their differing workflows, budgets and evaluators do not constitute a controlled delegation experiment.

## Detailed workflow comparison

## PD-L1 / scFv — workflow comparison

Three completed routes provide generation and eligibility records; two provide paired candidate scores. **t002r1_agcdr1_c5**, from the backbone-plus-sequence route, has the strongest candidate ipTM (**0.8383**) and recovers two requested hotspots. The H5 structural reconstruction is reported separately from new-candidate evaluation.

### Completed workflows

| Run | Route | Returned designs | Evaluated / eligible |
| --- | --- | --- | --- |
| run_001_antibmpnn_20261114_110304_1c10da | Sequence-only | 8 paired designs + recombination record | 5 evaluated |
| run_002_rfantibody_20261114_110304_1c10da | RF-Antibody | 16 VH-only returns | 0 paired-eligible |
| run_003_agcdr_antibmpnn_20261114_110304_1c10da | Backbone + sequence | 8 candidates | 8 evaluated |

### Cross-workflow summary

| Run | Evaluated | ipTM range ↑ | pLDDT range (0–1) | Hotspot-positive | Highest-ipTM candidate |
| --- | --- | --- | --- | --- | --- |
| run_001_antibmpnn_20261114_110304_1c10da | 5 | 0.2809–0.4559 | 0.8885–0.9304 | 0/5 | t002r1_bmpnn_02 |
| run_003_agcdr_antibmpnn_20261114_110304_1c10da | 8 | 0.3669–0.8383 | 0.8516–0.9083 | 5/8 | t002r1_agcdr1_c5 |

### Evaluated candidates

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

### H5 reference reconstruction

| Calculated endpoint | Published H5 AF3 | Saved H5 Boltz2 | Difference |
| --- | --- | --- | --- |
| Global Cα RMSD ↓ | 1.25 Å | 2.05 Å | +0.80 Å |

The saved H5 reconstruction has ipTM **0.9265**, pLDDT **0.921** and interface-residue recovery **21/23 (91.3%)**. Its CDR RMSDs are H1/H2/H3 = 1.21/2.12/3.72 Å and L1/L2/L3 = 1.79/0.86/3.08 Å.

### Benchmark interpretation

The backbone-plus-sequence route improves the candidate ipTM maximum by **0.3824** over sequence-only (0.8383 versus 0.4559), and five of its eight evaluated candidates recover at least one requested hotspot. This supports that route within the recorded local screen. The strongest candidate confidence is below the H5 reconstruction control, and the saved H5 RMSD is 0.80 Å above the published AF3 result. These are distinct comparisons: the published RMSD benchmarks H5 reconstruction, while route selection uses the calculated candidate confidence and hotspot evidence.

### Results figures

![Calculated candidate and workflow comparison](https://raw.githubusercontent.com/boltzmannlabs/science-environments/92466771de5cf403bf6d1eea2d39079a06b75dfb/environments/monoclonal_antibody_design/benchmark/evaluation/task_002_pdl1_epitope_targeted_scfv_design/cross_run/figures/results_comparison.png)

**Results chart.** The left panel compares candidate confidence across the sequence-only and backbone-plus-sequence routes. The right panel compares H5 reconstruction RMSD between the published AF3 result and the saved Boltz2 reconstruction. Candidate confidence and H5 reconstruction accuracy are separate endpoints.

![Executed workflow steps](https://raw.githubusercontent.com/boltzmannlabs/science-environments/92466771de5cf403bf6d1eea2d39079a06b75dfb/environments/monoclonal_antibody_design/benchmark/evaluation/task_002_pdl1_epitope_targeted_scfv_design/cross_run/figures/workflow_results.png)

**Workflow diagram.** The three lanes show the completed routes and where each reaches candidate prediction or paired-chain eligibility assessment. The figure preserves the distinction between returned designs and evaluated paired candidates.

### Saved evidence

[H5 control metrics](https://github.com/boltzmannlabs/science-environments/blob/92466771de5cf403bf6d1eea2d39079a06b75dfb/environments/monoclonal_antibody_design/runs/task_002_pdl1_epitope_targeted_scfv_design/run_010_diffab_boltz2_specialist_20261123/inputs/observed_source_artifacts/run_001_antibmpnn_sequence_only/inputs/controls/h5/metrics.csv) · [run_001_antibmpnn_20261114_110304_1c10da: metrics](../../../../results/TASK-002/run_001_antibmpnn_20261114_110304_1c10da/metrics.csv) · [run_001_antibmpnn_20261114_110304_1c10da: shortlist](../../../../results/TASK-002/run_001_antibmpnn_20261114_110304_1c10da/shortlist.csv) · [run_001_antibmpnn_20261114_110304_1c10da: report](../../../../results/TASK-002/run_001_antibmpnn_20261114_110304_1c10da/scientific_report.md) · [run_002_rfantibody_20261114_110304_1c10da: shortlist](../../../../results/TASK-002/run_002_rfantibody_20261114_110304_1c10da/shortlist.csv) · [run_002_rfantibody_20261114_110304_1c10da: report](../../../../results/TASK-002/run_002_rfantibody_20261114_110304_1c10da/scientific_report.md) · [run_003_agcdr_antibmpnn_20261114_110304_1c10da: metrics](../../../../results/TASK-002/run_003_agcdr_antibmpnn_20261114_110304_1c10da/metrics.csv) · [run_003_agcdr_antibmpnn_20261114_110304_1c10da: shortlist](../../../../results/TASK-002/run_003_agcdr_antibmpnn_20261114_110304_1c10da/shortlist.csv) · [run_003_agcdr_antibmpnn_20261114_110304_1c10da: report](../../../../results/TASK-002/run_003_agcdr_antibmpnn_20261114_110304_1c10da/scientific_report.md). [Published reference](../../../definitions/TASK-002/reference.md).

### run_004_diffab_legacy_4907b555ae5a — DiffAb all-CDR codesign, parent-faithful assembly, local Boltz-2 matched evaluation
| Run | Route | Returned designs | Evaluated / eligible |
| --- | --- | --- | --- |
| run_004_diffab_legacy_4907b555ae5a | Backbone+sequence codesign (DiffAb, local) | 16 paired scFv designs | 16 evaluated; 4 eligible |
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

![run_004 results](https://raw.githubusercontent.com/boltzmannlabs/science-environments/92466771de5cf403bf6d1eea2d39079a06b75dfb/environments/monoclonal_antibody_design/results/task_002_pdl1_epitope_targeted_scfv_design/run_010_diffab_boltz2_specialist_20261123/artifacts/figures/run004_results.png)

**run_004 chart.** Left: Boltz-2 ipTM per candidate (dashed line: 0.75 eligibility threshold; blue: hotspot recovery >=3; orange: parent control). Right: requested-epitope hotspot recovery (A37/A39/A41/A96/A98). Single-predictor evidence under the frozen split convention; not structural accuracy vs H5.

## Route-level result

| Endpoint | Earlier AgCDR route | Specialist DiffAb route | Difference |
|---|---|---|---|
| Best candidate ipTM (different routes) | 0.8383 | 0.8796 | +0.0413 |

This is a descriptive workflow comparison, rather than an isolated effect of specialist delegation.

[Evaluation guide](../../README.md).
