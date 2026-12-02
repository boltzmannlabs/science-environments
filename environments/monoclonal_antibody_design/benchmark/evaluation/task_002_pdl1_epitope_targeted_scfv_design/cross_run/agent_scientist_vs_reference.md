# Task 2: Agent Scientist vs reference — pdl1 epitope targeted scfv design

Task **2** · 3 Agent Scientist and 2 specialist scientific records · 5 linked chat records. Repeated tables and chat views retain their identities and are not counted as independent experiments.

[Published reference and metric definitions](../../../definitions/task_002_pdl1_epitope_targeted_scfv_design/reference.md).

[Agent Scientist vs reference](agent_scientist_vs_reference.md) · [Antibody specialist vs reference](specialist_vs_reference.md) · [Agent Scientist vs antibody specialist](agent_scientist_vs_specialist.md)

Agent Scientist results below combine the recorded workflows, candidate/control comparisons and original published reference context.

## Runs included

| Run / evidence record | Mode | Recorded status | Evidence type | Files |
|---|---|---|---|---|
| run_001_antibmpnn_sequence_only | Agent Scientist | completed | scientific record | [run](../../../../runs/task_002_pdl1_epitope_targeted_scfv_design/run_001_antibmpnn_sequence_only/run.json) · [config](../../../../config/tasks/task_002_pdl1_epitope_targeted_scfv_design/run_001_antibmpnn_sequence_only.json) · [results](../../../../results/task_002_pdl1_epitope_targeted_scfv_design/run_001_antibmpnn_sequence_only/REPORT.md) |
| run_002_rf_antibody | Agent Scientist | completed | scientific record | [run](../../../../runs/task_002_pdl1_epitope_targeted_scfv_design/run_002_rf_antibody/run.json) · [config](../../../../config/tasks/task_002_pdl1_epitope_targeted_scfv_design/run_002_rf_antibody.json) · [results](../../../../results/task_002_pdl1_epitope_targeted_scfv_design/run_002_rf_antibody/REPORT.md) |
| run_003_agcdr_antibmpnn | Agent Scientist | completed | scientific record | [run](../../../../runs/task_002_pdl1_epitope_targeted_scfv_design/run_003_agcdr_antibmpnn/run.json) · [config](../../../../config/tasks/task_002_pdl1_epitope_targeted_scfv_design/run_003_agcdr_antibmpnn.json) · [results](../../../../results/task_002_pdl1_epitope_targeted_scfv_design/run_003_agcdr_antibmpnn/REPORT.md) |
| run_006_rfdiffusion_boltz2_normal_20261110 | Agent Scientist | partial | chat: task2 | [run](../../../../runs/task_002_pdl1_epitope_targeted_scfv_design/run_006_rfdiffusion_boltz2_normal_20261110/run.json) · [config](../../../../config/tasks/task_002_pdl1_epitope_targeted_scfv_design/run_006_rfdiffusion_boltz2_normal_20261110.json) · [results](../../../../results/task_002_pdl1_epitope_targeted_scfv_design/run_006_rfdiffusion_boltz2_normal_20261110/REPORT.md) |
| run_007_antibmpnn_agcdr_audit_normal_20261114 | Agent Scientist | partial | chat: task2_1 | [run](../../../../runs/task_002_pdl1_epitope_targeted_scfv_design/run_007_antibmpnn_agcdr_audit_normal_20261114/run.json) · [config](../../../../config/tasks/task_002_pdl1_epitope_targeted_scfv_design/run_007_antibmpnn_agcdr_audit_normal_20261114.json) · [results](../../../../results/task_002_pdl1_epitope_targeted_scfv_design/run_007_antibmpnn_agcdr_audit_normal_20261114/REPORT.md) |

Reference columns distinguish published literature values from executed native/parent controls. Leaders apply to the stated metric, predictor, construct and sample scope. Score changes are computational results.

## Candidate results and metric leaders

## PD-L1 / scFv — workflow comparison


Three completed routes provide generation and eligibility records; two provide paired candidate scores. **t002r1_agcdr1_c5**, from the backbone-plus-sequence route, has the strongest candidate ipTM (**0.8383**) and recovers two requested hotspots. The H5 structural reconstruction is reported separately from new-candidate evaluation.

### Completed workflows

| Run | Route | Returned designs | Evaluated / eligible |
| --- | --- | --- | --- |
| run_001_antibmpnn_sequence_only | Sequence-only | 8 paired designs + recombination record | 5 evaluated |
| run_002_rf_antibody | RF-Antibody | 16 VH-only returns | 0 paired-eligible |
| run_003_agcdr_antibmpnn | Backbone + sequence | 8 candidates | 8 evaluated |

### Cross-workflow summary

| Run | Evaluated | ipTM range ↑ | pLDDT range (0–1) | Hotspot-positive | Highest-ipTM candidate |
| --- | --- | --- | --- | --- | --- |
| run_001_antibmpnn_sequence_only | 5 | 0.2809–0.4559 | 0.8885–0.9304 | 0/5 | t002r1_bmpnn_02 |
| run_003_agcdr_antibmpnn | 8 | 0.3669–0.8383 | 0.8516–0.9083 | 5/8 | t002r1_agcdr1_c5 |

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

![Calculated candidate and workflow comparison](figures/results_comparison.png)

**Results chart.** The left panel compares candidate confidence across the sequence-only and backbone-plus-sequence routes. The right panel compares H5 reconstruction RMSD between the published AF3 result and the saved Boltz2 reconstruction. Candidate confidence and H5 reconstruction accuracy are separate endpoints.

![Executed workflow steps](figures/workflow_results.png)

**Workflow diagram.** The three lanes show the completed routes and where each reaches candidate prediction or paired-chain eligibility assessment. The figure preserves the distinction between returned designs and evaluated paired candidates.

### Saved evidence

[H5 control metrics](../../../../runs/task_002_pdl1_epitope_targeted_scfv_design/run_001_antibmpnn_sequence_only/inputs/controls/h5/metrics.csv) · [run_001_antibmpnn_sequence_only: metrics](../../../../results/task_002_pdl1_epitope_targeted_scfv_design/run_001_antibmpnn_sequence_only/metrics.csv) · [run_001_antibmpnn_sequence_only: shortlist](../../../../results/task_002_pdl1_epitope_targeted_scfv_design/run_001_antibmpnn_sequence_only/shortlist.csv) · [run_001_antibmpnn_sequence_only: report](../../../../results/task_002_pdl1_epitope_targeted_scfv_design/run_001_antibmpnn_sequence_only/scientific_report.md) · [run_002_rf_antibody: shortlist](../../../../results/task_002_pdl1_epitope_targeted_scfv_design/run_002_rf_antibody/shortlist.csv) · [run_002_rf_antibody: report](../../../../results/task_002_pdl1_epitope_targeted_scfv_design/run_002_rf_antibody/scientific_report.md) · [run_003_agcdr_antibmpnn: metrics](../../../../results/task_002_pdl1_epitope_targeted_scfv_design/run_003_agcdr_antibmpnn/metrics.csv) · [run_003_agcdr_antibmpnn: shortlist](../../../../results/task_002_pdl1_epitope_targeted_scfv_design/run_003_agcdr_antibmpnn/shortlist.csv) · [run_003_agcdr_antibmpnn: report](../../../../results/task_002_pdl1_epitope_targeted_scfv_design/run_003_agcdr_antibmpnn/scientific_report.md). [Published reference](../../../definitions/task_002_pdl1_epitope_targeted_scfv_design/reference.md).

## Complete benchmark tables

Each table preserves its original columns, units, sampling labels and comparison scope. Named revisions are retained as revisions, not additional experiments. Chat-observed tables document saved evidence and do not independently establish who generated it.

<details>
<summary>Table 1: scientific table — 6 rows</summary>


Records: `run_001_antibmpnn_sequence_only`, `run_002_rf_antibody`, `run_003_agcdr_antibmpnn`.


[benchmark_comparison.csv](../../../../results/task_002_pdl1_epitope_targeted_scfv_design/run_001_antibmpnn_sequence_only/benchmark_comparison.csv). Byte-identical copies are displayed once.


| published_metric | published_value | scope | our_metric | our_value | protocol_compatibility | comparison | interpretation |
|---|---|---|---|---|---|---|---|
| H5 predicted-vs-experimental global CA RMSD | 1.25 | individual PD-L1/H5 complex (AF3) | H5 reconstruction global CA RMSD (Boltz2) | 2.05 | same protocol family (cofolding prediction vs cryo-EM), different predictor | below reference | Boltz2 reconstruction is 0.8 A looser than published AF3 value; interface recovery 21/23 and hotspot-patch recovery keep it an acceptable control; difference attributed to predictor, not protocol |
| PD-L1 scFv designs passing computational filters | 470 | campaign yield (Germinal) | candidates generated and evaluated | 16 (8 sequence-only + 8 agcdr1) | not comparable | inconclusive | campaign yield depends on sampling budget (8 generations per AntiBMPNN call, server-fixed); not a per-candidate quality metric; not attempted to match |
| Designs selected for experimental validation | 48 | selection count | shortlist size | 5 | not comparable | inconclusive | our shortlist is computational only; no experimental validation performed in this run |
| CDR identity to known sequences | ~40%; &lt;52% | scFv novelty across design context | CDR identity to trastuzumab parent | not_computed | differing definition | not_computed | novelty DB search not run; would require SAbDab/CDR database alignment; not substituted for binding evidence |
| Interface similarity IS &lt;= 0.2 | IS &lt;= 0.2 | novelty comparison | interface similarity | not_computed | differing definition | not_computed | IS metric implementation unavailable in Boltzmann/ToolUniverse set; left empty rather than proxied |
| H5 pLDDT/ipTM/PAE/pDockQ (candidate-level) | Not verified (no published numbers) | published candidate-level values | H5 control ipTM/pLDDT | 0.927 / 0.921 | no published reference values | not_comparable | benchmark file itself marks these Not Verified; our values recorded as reference-only |


</details>

<details>
<summary>Table 2: chat-observed table — 13 rows</summary>


Records: `run_006_rfdiffusion_boltz2_normal_20261110`.


[benchmark_comparison.csv](../../../../results/task_002_pdl1_epitope_targeted_scfv_design/run_006_rfdiffusion_boltz2_normal_20261110/artifacts/20261110_rf_antibody_boltz2/benchmark_comparison.csv). Byte-identical copies are displayed once.


| metric | published_value | executed_value | unit_or_scale | scope | comparability | source_or_evidence |
|---|---|---|---|---|---|---|
| H5 predicted-vs-experimental global Cα RMSD | 1.25 | 14.94 | Å | H5 reference reconstruction; different model roles | not_directly_comparable | Germinal Nat Biotechnol 2026; evidence/task002_h5_rmsd.json |
| H5 VH Cα RMSD |  | 19.11 | Å | H5 reference reconstruction | not_comparable | evidence/task002_h5_rmsd.json |
| H5 VL Cα RMSD |  | 8.23 | Å | H5 reference reconstruction | not_comparable | evidence/task002_h5_rmsd.json |
| Whole-complex Cα RMSD |  | 12.72 | Å | H5 reference reconstruction | not_comparable | evidence/task002_h5_rmsd.json |
| Boltz-2 complex pTM |  | 0.944 | score | H5 reference reconstruction | executed | evidence/task002_h5_rmsd.json |
| Boltz-2 complex ipTM |  | 0.926 | score | H5 reference reconstruction | executed | evidence/task002_h5_rmsd.json |
| RF-Antibody generated candidates | 20 |  | count | Generation population | executed | evidence/raw/platform_outputs/rfantibody_candidates.json |
| RF-Antibody locally evaluated candidates | 10 |  | count | Boltz-2 candidate evaluation | executed | candidates.csv |
| RF-Antibody epitope-engaged candidates | 8/10 |  | fraction | All five declared hotspots engaged | executed | evidence/benchmark_comparison.md |
| Shortlisted candidates | 5 |  | count | Four epitope-engaged plus one contrast candidate | executed | shortlist.csv |
| Interface similarity (iAlign IS) | ≤0.2 | UNAVAILABLE | IS score | Germinal PD-L1 scFv novelty against PDB/OAS known complexes and design set | not_reproduced | benchmark task file; exact iAlign/database inputs not retained |
| AF-M iPAE / AF3 PAE filter | iPAE &lt;0.35; PAE &lt;8 Å | UNAVAILABLE | confidence/error threshold | Germinal design-stage and AF3 final filters | not_comparable | benchmark task file; Boltz-2 ipDE is not PAE |
| PD-L1 designs passing Germinal filters | 470 | 20 generated; 10 evaluated; 5 shortlisted | count | Campaign yield vs this single RF-Antibody fallback run | not_comparable | benchmark task file; candidates.csv |


</details>


[Evaluation guide](../../README.md).
