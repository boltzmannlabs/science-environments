# Task 3: Agent Scientist vs reference — pd1 framework guided cdr design

Task **3** · 4 Agent Scientist and 1 specialist scientific records · 5 linked chat records. Repeated tables and chat views retain their identities and are not counted as independent experiments.

[Published reference and metric definitions](../../../definitions/task_003_pd1_framework_guided_cdr_design/reference.md).

[Agent Scientist vs reference](agent_scientist_vs_reference.md) · [Antibody specialist vs reference](specialist_vs_reference.md) · [Agent Scientist vs antibody specialist](agent_scientist_vs_specialist.md)

Agent Scientist results below combine the recorded workflows, candidate/control comparisons and original published reference context.

## Runs included

| Run / evidence record | Mode | Recorded status | Evidence type | Files |
|---|---|---|---|---|
| run_001_rf_antibody | Agent Scientist | completed | scientific record | [run](../../../../runs/task_003_pd1_framework_guided_cdr_design/run_001_rf_antibody/run.json) · [config](../../../../config/tasks/task_003_pd1_framework_guided_cdr_design/run_001_rf_antibody.json) · [results](../../../../results/task_003_pd1_framework_guided_cdr_design/run_001_rf_antibody/REPORT.md) |
| run_002_agcdr_antibmpnn | Agent Scientist | completed | scientific record | [run](../../../../runs/task_003_pd1_framework_guided_cdr_design/run_002_agcdr_antibmpnn/run.json) · [config](../../../../config/tasks/task_003_pd1_framework_guided_cdr_design/run_002_agcdr_antibmpnn.json) · [results](../../../../results/task_003_pd1_framework_guided_cdr_design/run_002_agcdr_antibmpnn/REPORT.md) |
| run_003_prodigy_ipsae_evaluation | Agent Scientist | completed | scientific record | [run](../../../../runs/task_003_pd1_framework_guided_cdr_design/run_003_prodigy_ipsae_evaluation/run.json) · [config](../../../../config/tasks/task_003_pd1_framework_guided_cdr_design/run_003_prodigy_ipsae_evaluation.json) · [results](../../../../results/task_003_pd1_framework_guided_cdr_design/run_003_prodigy_ipsae_evaluation/REPORT.md) |
| run_004_diffab_igdesign_comparison | Agent Scientist | completed | scientific record | [run](../../../../runs/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison/run.json) · [config](../../../../config/tasks/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison.json) · [results](../../../../results/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison/REPORT.md) |
| run_006_rfdiffusion_preflight_normal_20261110 | Agent Scientist | partial | chat: task3 | [run](../../../../runs/task_003_pd1_framework_guided_cdr_design/run_006_rfdiffusion_preflight_normal_20261110/run.json) · [config](../../../../config/tasks/task_003_pd1_framework_guided_cdr_design/run_006_rfdiffusion_preflight_normal_20261110.json) · [results](../../../../results/task_003_pd1_framework_guided_cdr_design/run_006_rfdiffusion_preflight_normal_20261110/REPORT.md) |
| run_007_agcdr_antibmpnn_boltz2_normal_20261114 | Agent Scientist | partial | chat: task3_1 | [run](../../../../runs/task_003_pd1_framework_guided_cdr_design/run_007_agcdr_antibmpnn_boltz2_normal_20261114/run.json) · [config](../../../../config/tasks/task_003_pd1_framework_guided_cdr_design/run_007_agcdr_antibmpnn_boltz2_normal_20261114.json) · [results](../../../../results/task_003_pd1_framework_guided_cdr_design/run_007_agcdr_antibmpnn_boltz2_normal_20261114/REPORT.md) |

Reference columns distinguish published literature values from executed native/parent controls. Leaders apply to the stated metric, predictor, construct and sample scope. Score changes are computational results.

## Candidate results and metric leaders

## PD-1 / paired framework — workflow comparison


**PD1T3-019** is the interface-confidence leader and the first-ranked candidate in the saved ipSAE follow-up. It exceeds the matched H965 prediction on both VH/VL ipTM and VH/VL ipSAE. **PD1T3-038** leads candidate predicted energy on both pair records; its VL score is more favorable than H965 and its VH score is less favorable.

### Completed workflows and evaluation lineage

| Run | Role | Calculated output |
| --- | --- | --- |
| run_001_rf_antibody | RF-Antibody design + gating | 40 returned; 0 framework/length-eligible |
| run_002_agcdr_antibmpnn | Backbone diversification + AntiBMPNN + Boltz2 | 160 generated; 115 gate-passing; 5 screened + H965 |
| run_003_prodigy_ipsae_evaluation | Follow-up evaluation of run_002_agcdr_antibmpnn models | 12 Prodigy model records; one ipSAE batch |

### Matched interface-confidence comparison

Bold values exceed the matched control. VH and VL refer to separate PD-1 pair records.

| Candidate | VH ipTM ↑ | VL ipTM ↑ | VH ipSAE ↑ | VL ipSAE ↑ |
| --- | --- | --- | --- | --- |
| H965_control | 0.8953 | 0.7172 | 0.785058 | 0.269031 |
| PD1T3-011 | **0.9404** | 0.6770 | **0.891207** | 0.181306 |
| PD1T3-019 | **0.9453** | **0.9163** | **0.899311** | **0.815554** |
| PD1T3-038 | 0.8716 | **0.8559** | 0.726325 | **0.641322** |
| PD1T3-054 | 0.8818 | **0.7890** | 0.755745 | **0.390241** |
| PD1T3-069 | 0.7218 | **0.8334** | 0.317890 | **0.468605** |

### Predicted energy comparison

Prodigy values retain the saved **raw reported units**. Bold values are lower than the H965 control.

| Candidate | VH score ↓ | VL score ↓ |
| --- | --- | --- |
| H965_control | -13.1 | -9.7 |
| PD1T3-011 | -12.4 | -8.9 |
| PD1T3-019 | -10.9 | **-10.1** |
| PD1T3-038 | -12.6 | **-13.7** |
| PD1T3-054 | -10.9 | **-11.8** |
| PD1T3-069 | -7.9 | **-10.9** |

### Leading candidate gains

| PD1T3-019 endpoint | H965 control | Candidate | Candidate − control |
| --- | --- | --- | --- |
| VH ipTM | 0.8953 | 0.9453 | **+0.0500** |
| VL ipTM | 0.7172 | 0.9163 | **+0.1991** |
| VH ipSAE | 0.785058 | 0.899311 | **+0.114253** |
| VL ipSAE | 0.269031 | 0.815554 | **+0.546523** |

### Benchmark interpretation

The published reference includes panel-level discrimination and recovery benchmarks. This comparison evaluates the generated candidates against a **matched local H965 control** using candidate-level structural scores. **2/5** candidates exceed the VH ipTM control and **4/5** exceed the VL control. PD1T3-019 improves VH/VL ipTM by **+0.0500/+0.1991** and VH/VL ipSAE by **+0.114253/+0.546523**.

PD1T3-038 provides a complementary energy result: VL Prodigy **−13.7** versus H965 **−9.7**, a difference of **−4.0 raw units**; its VH value is −12.6 versus −13.1. The confidence and energy tables therefore support different metric leaders. The saved follow-up shortlist prioritizes PD1T3-019 by the summed VH/VL ipSAE criterion.

### Results figures

![Calculated candidate and workflow comparison](figures/results_comparison.png)

**Results chart.** The four panels compare VH/VL ipTM and VH/VL ipSAE with the matched local H965 control. Dashed lines identify the control, while stars highlight PD1T3-019. The follow-up interface scores use the same candidate models as the prediction stage.

![Executed workflow steps](figures/workflow_results.png)

**Workflow diagram.** The diagram separates the RF-Antibody generation/gating route from the backbone-plus-sequence route. It also shows that run_003_prodigy_ipsae_evaluation is follow-up scoring of run_002_agcdr_antibmpnn models, rather than a separate candidate-generation campaign.

### Saved evidence

[run_001_rf_antibody: metrics](../../../../results/task_003_pd1_framework_guided_cdr_design/run_001_rf_antibody/metrics.csv) · [run_001_rf_antibody: shortlist](../../../../results/task_003_pd1_framework_guided_cdr_design/run_001_rf_antibody/shortlist.csv) · [run_001_rf_antibody: report](../../../../results/task_003_pd1_framework_guided_cdr_design/run_001_rf_antibody/scientific_report.md) · [run_002_agcdr_antibmpnn: metrics](../../../../results/task_003_pd1_framework_guided_cdr_design/run_002_agcdr_antibmpnn/metrics.csv) · [run_002_agcdr_antibmpnn: shortlist](../../../../results/task_003_pd1_framework_guided_cdr_design/run_002_agcdr_antibmpnn/shortlist.csv) · [run_002_agcdr_antibmpnn: report](../../../../results/task_003_pd1_framework_guided_cdr_design/run_002_agcdr_antibmpnn/scientific_report.md) · [run_003_prodigy_ipsae_evaluation: metrics](../../../../results/task_003_pd1_framework_guided_cdr_design/run_003_prodigy_ipsae_evaluation/metrics.csv) · [run_003_prodigy_ipsae_evaluation: shortlist](../../../../results/task_003_pd1_framework_guided_cdr_design/run_003_prodigy_ipsae_evaluation/shortlist.csv) · [run_003_prodigy_ipsae_evaluation: report](../../../../results/task_003_pd1_framework_guided_cdr_design/run_003_prodigy_ipsae_evaluation/scientific_report.md). [Published reference](../../../definitions/task_003_pd1_framework_guided_cdr_design/reference.md).

### run_004_diffab_igdesign_comparison — two-arm matched comparison (2026-11-24)

New generation route distinct from runs 001–003: both arms condition on the identical frozen stage-0 framework/PD-1 pose and are evaluated in one matched stack with H965 and D12 scored in-pipeline.

| Stage | Result |
| --- | --- |
| DiffAb codesign [H3,L3], seed 20261123 | 32/32 unique, framework byte-exact |
| IgDesign fp16, seeds 2000–2031 | 32→30 unique, framework byte-exact |
| Gates | 55/62 pass (7 DiffAb N-glyc hard-fails) |
| Evaluated pool | 48 records (25 W2 / 21 W3 + comparators) |
| Frozen selection (18:54:26Z, pre-outcome) | strict-cap 8 (4+4); cap-then-fill 10 |

Screening (Protenix seed 101 × 5): arm medians ipTM 0.6357 (DiffAb, n=21) vs 0.7046 (IgDesign, n=25); matched comparators H965 0.6501 / D12 0.6154; **33/46 evaluated candidates above H965 ipTM, 43/46 above D12**. Refinement (seeds 101/102/103 × 5): 10/10 records; shortlist best-of-15 0.65–0.8236. Boltz-2 concordance is **discordant** (global sign-agreement 12/28 = 0.43; ab-ag pair 14/28 = 0.50) and reorders the comparators (H965 0.7502 < D12 0.8512); the two predictors are never averaged, so cross-predictor ranking confidence is limited. 0 near-duplicates to either comparator.

Published panel/campaign/reconstruction aggregates remain separate source_reported records (benchmark_comparison.csv, 454 labelled rows); no computed AUROC/EF/AAR was produced for run_004.

![run_004 candidate and arm comparison](figures/results_comparison_run004.png)

**run_004 results chart.** Per-candidate screening-metric distributions by arm (ipTM, epitope-overlap, CDR pLDDT, paratope size) with matched H965 (dashed) and D12 (dotted) controls; stars mark the frozen strict-cap shortlist.

![run_004 executed workflow](figures/workflow_results_run004.png)

**run_004 workflow diagram.** Frozen stage-0 inputs feed the two design arms; shared gates pool 48 records into screening, sequence metrics and the pre-registered frozen selection, followed by refinement, Boltz-2 concordance and the label-guarded bundle.

Evidence: [run_004 report](../../../../results/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison/scientific_report.md) · [run_004 metrics](../../../../results/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison/metrics.csv) · [run_004 bundle benchmark rows](../../../../results/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison/benchmark_comparison.csv).

## Complete benchmark tables

Each table preserves its original columns, units, sampling labels and comparison scope. Named revisions are retained as revisions, not additional experiments. Chat-observed tables document saved evidence and do not independently establish who generated it.

<details>
<summary>Table 1: scientific table — 37 rows</summary>


Records: `run_002_agcdr_antibmpnn`.


[benchmark_comparison.csv](../../../../results/task_003_pd1_framework_guided_cdr_design/run_002_agcdr_antibmpnn/benchmark_comparison.csv). Byte-identical copies are displayed once.


| record_type | record_id | metric | value | scope | source |
|---|---|---|---|---|---|
| individual_new_candidate | PD1T3-019 | iptm_PD1_VH | 0.9453 | our Boltz2 prediction, single candidate | run_001 |
| individual_new_candidate | PD1T3-019 | iptm_PD1_VL | 0.9163 | our Boltz2 prediction, single candidate | run_001 |
| individual_new_candidate | PD1T3-019 | n_overlap_PDL1_surface | 26 | model-derived contacts | run_001 |
| individual_new_candidate | PD1T3-019 | H3_identity_to_H965 | 1/8 | novelty distance | run_001 |
| individual_new_candidate | PD1T3-019 | thermal_stability_esm_C | 79.04932403564453 | ESM prediction | run_001 |
| individual_new_candidate | PD1T3-019 | solubility_esm | 1 | ESM prediction | run_001 |
| individual_new_candidate | PD1T3-011 | iptm_PD1_VH | 0.9404 | our Boltz2 prediction, single candidate | run_001 |
| individual_new_candidate | PD1T3-011 | iptm_PD1_VL | 0.677 | our Boltz2 prediction, single candidate | run_001 |
| individual_new_candidate | PD1T3-011 | n_overlap_PDL1_surface | 19 | model-derived contacts | run_001 |
| individual_new_candidate | PD1T3-011 | H3_identity_to_H965 | 0/8 | novelty distance | run_001 |
| individual_new_candidate | PD1T3-011 | thermal_stability_esm_C | 77.66149139404297 | ESM prediction | run_001 |
| individual_new_candidate | PD1T3-011 | solubility_esm | 1 | ESM prediction | run_001 |
| individual_new_candidate | PD1T3-054 | iptm_PD1_VH | 0.8818 | our Boltz2 prediction, single candidate | run_001 |
| individual_new_candidate | PD1T3-054 | iptm_PD1_VL | 0.789 | our Boltz2 prediction, single candidate | run_001 |
| individual_new_candidate | PD1T3-054 | n_overlap_PDL1_surface | 23 | model-derived contacts | run_001 |
| individual_new_candidate | PD1T3-054 | H3_identity_to_H965 | 0/8 | novelty distance | run_001 |
| individual_new_candidate | PD1T3-054 | thermal_stability_esm_C | 69.59105682373047 | ESM prediction | run_001 |
| individual_new_candidate | PD1T3-054 | solubility_esm | 1 | ESM prediction | run_001 |
| individual_new_candidate | PD1T3-038 | iptm_PD1_VH | 0.8716 | our Boltz2 prediction, single candidate | run_001 |
| individual_new_candidate | PD1T3-038 | iptm_PD1_VL | 0.8559 | our Boltz2 prediction, single candidate | run_001 |
| individual_new_candidate | PD1T3-038 | n_overlap_PDL1_surface | 22 | model-derived contacts | run_001 |
| individual_new_candidate | PD1T3-038 | H3_identity_to_H965 | 0/8 | novelty distance | run_001 |
| individual_new_candidate | PD1T3-038 | thermal_stability_esm_C | 80.1585464477539 | ESM prediction | run_001 |
| individual_new_candidate | PD1T3-038 | solubility_esm | 1 | ESM prediction | run_001 |
| individual_new_candidate | PD1T3-069 | iptm_PD1_VH | 0.7218 | our Boltz2 prediction, single candidate | run_001 |
| individual_new_candidate | PD1T3-069 | iptm_PD1_VL | 0.8334 | our Boltz2 prediction, single candidate | run_001 |
| individual_new_candidate | PD1T3-069 | n_overlap_PDL1_surface | 16 | model-derived contacts | run_001 |
| individual_new_candidate | PD1T3-069 | H3_identity_to_H965 | 1/8 | novelty distance | run_001 |
| individual_new_candidate | PD1T3-069 | thermal_stability_esm_C | 68.31668853759766 | ESM prediction | run_001 |
| individual_new_candidate | PD1T3-069 | solubility_esm | 1 | ESM prediction | run_001 |
| individual_control | H965 | iptm_PD1_VH_our_prediction | 0.8953 | our Boltz2 prediction of published H965 (paper never published individual values) | run_001 |
| individual_control | H965 | iptm_PD1_VL_our_prediction | 0.7172 | our Boltz2 prediction of published H965 | run_001 |
| individual_control | H965 | KD_nM_measured | 81.6 | published SPR measurement (Suppl. Table 7) | PMC12815924 |
| screening_panel | PD-1_745_panel | AUROC | 0.76 | published aggregate; NOT reproduced (panel unavailable) | paper |
| screening_panel | PD-1_745_panel | top1pct_enrichment | 7.41 | published aggregate; NOT reproduced | paper |
| screening_panel | design_campaign | discrimination_AUROC | 0.95 | published aggregate; distinct from 745-panel AUROC; NOT reproduced | paper |
| reconstruction | SAbDab-22-DesignAb | CDRH3_AAR_epitope_informed | 0.317 | published aggregate recovery; NOT a binding metric; NOT H965-specific | paper |


</details>

<details>
<summary>Table 2: scientific table — 22 rows</summary>


Records: `run_003_prodigy_ipsae_evaluation`.


[benchmark_comparison.csv](../../../../results/task_003_pd1_framework_guided_cdr_design/run_003_prodigy_ipsae_evaluation/benchmark_comparison.csv). Byte-identical copies are displayed once.


| candidate_id | record_type | pair | metric | candidate_value | h965_control_value | delta_vs_control | comparison_verdict | reference_value | reference_source | notes |
|---|---|---|---|---|---|---|---|---|---|---|
| PD1T3-019 | candidate | PD1:VH | prodigy_binding_affinity_raw | -10.9 | -13.1 | 2.2 | less favorable (higher) |  |  | structure-based prediction on Boltz2 model; raw units uninterpreted |
| PD1T3-019 | candidate | PD1:VH | ipSAE_A_B_asym | 0.899311 | 0.785058 | 0.114253 | above control |  |  | PAE-weighted interface score, higher = more confident interface |
| PD1T3-019 | candidate | PD1:VL | prodigy_binding_affinity_raw | -10.1 | -9.7 | -0.4 | more favorable (lower) |  |  | structure-based prediction on Boltz2 model; raw units uninterpreted |
| PD1T3-019 | candidate | PD1:VL | ipSAE_A_B_asym | 0.815554 | 0.269031 | 0.546523 | above control |  |  | PAE-weighted interface score, higher = more confident interface |
| PD1T3-011 | candidate | PD1:VH | prodigy_binding_affinity_raw | -12.4 | -13.1 | 0.7 | less favorable (higher) |  |  | structure-based prediction on Boltz2 model; raw units uninterpreted |
| PD1T3-011 | candidate | PD1:VH | ipSAE_A_B_asym | 0.891207 | 0.785058 | 0.106149 | above control |  |  | PAE-weighted interface score, higher = more confident interface |
| PD1T3-011 | candidate | PD1:VL | prodigy_binding_affinity_raw | -8.9 | -9.7 | 0.8 | less favorable (higher) |  |  | structure-based prediction on Boltz2 model; raw units uninterpreted |
| PD1T3-011 | candidate | PD1:VL | ipSAE_A_B_asym | 0.181306 | 0.269031 | -0.087725 | below control |  |  | PAE-weighted interface score, higher = more confident interface |
| PD1T3-038 | candidate | PD1:VH | prodigy_binding_affinity_raw | -12.6 | -13.1 | 0.5 | less favorable (higher) |  |  | structure-based prediction on Boltz2 model; raw units uninterpreted |
| PD1T3-038 | candidate | PD1:VH | ipSAE_A_B_asym | 0.726325 | 0.785058 | -0.058733 | below control |  |  | PAE-weighted interface score, higher = more confident interface |
| PD1T3-038 | candidate | PD1:VL | prodigy_binding_affinity_raw | -13.7 | -9.7 | -4.0 | more favorable (lower) |  |  | structure-based prediction on Boltz2 model; raw units uninterpreted |
| PD1T3-038 | candidate | PD1:VL | ipSAE_A_B_asym | 0.641322 | 0.269031 | 0.372291 | above control |  |  | PAE-weighted interface score, higher = more confident interface |
| PD1T3-054 | candidate | PD1:VH | prodigy_binding_affinity_raw | -10.9 | -13.1 | 2.2 | less favorable (higher) |  |  | structure-based prediction on Boltz2 model; raw units uninterpreted |
| PD1T3-054 | candidate | PD1:VH | ipSAE_A_B_asym | 0.755745 | 0.785058 | -0.029313 | below control |  |  | PAE-weighted interface score, higher = more confident interface |
| PD1T3-054 | candidate | PD1:VL | prodigy_binding_affinity_raw | -11.8 | -9.7 | -2.1 | more favorable (lower) |  |  | structure-based prediction on Boltz2 model; raw units uninterpreted |
| PD1T3-054 | candidate | PD1:VL | ipSAE_A_B_asym | 0.390241 | 0.269031 | 0.12121 | above control |  |  | PAE-weighted interface score, higher = more confident interface |
| PD1T3-069 | candidate | PD1:VH | prodigy_binding_affinity_raw | -7.9 | -13.1 | 5.2 | less favorable (higher) |  |  | structure-based prediction on Boltz2 model; raw units uninterpreted |
| PD1T3-069 | candidate | PD1:VH | ipSAE_A_B_asym | 0.31789 | 0.785058 | -0.467168 | below control |  |  | PAE-weighted interface score, higher = more confident interface |
| PD1T3-069 | candidate | PD1:VL | prodigy_binding_affinity_raw | -10.9 | -9.7 | -1.2 | more favorable (lower) |  |  | structure-based prediction on Boltz2 model; raw units uninterpreted |
| PD1T3-069 | candidate | PD1:VL | ipSAE_A_B_asym | 0.468605 | 0.269031 | 0.199574 | above control |  |  | PAE-weighted interface score, higher = more confident interface |
| H965_control | control | PD1:VH+VL | measured_KD_SPR |  |  |  | reference_only | 81.6 | nM; paper Suppl. Table 7 (SPR) | experimental measurement; candidates have no measured values |
| PD1T3-019 | candidate | PD1:VH+VL | measured_KD_SPR | not_measured | 81.6 |  | not_comparable | 81.6 | nM; paper Suppl. Table 7 (SPR) | no experimental assay run in this task |


</details>

<details>
<summary>Table 3: scientific table — 454 rows</summary>


Records: `run_004_diffab_igdesign_comparison`.


[benchmark_comparison.csv](../../../../results/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison/benchmark_comparison.csv). Byte-identical copies are displayed once.


| record_class | record_id | tier | workflow | metric | value | unit | direction | evidence_basis | source_locator | notes |
|---|---|---|---|---|---|---|---|---|---|---|
| individual_within_run | W2_001 | refinement+screening | W2_igdesign | protenix_best_iptm | 0.8091 | dimensionless | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_001 | refinement+screening | W2_igdesign | protenix_best_plddt | 90.38 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_001 | refinement+screening | W2_igdesign | cdr_h3l3_plddt | 85.68 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_001 | refinement+screening | W2_igdesign | epitope_overlap_fraction | 0.1538 | fraction of 26-res 4ZQK PD-L1 mask | higher | computed (run_004 frozen stack) |  | CA&lt;10A, construct i = UniProt-24; structural overlap supports competition hypothesis only |
| individual_within_run | W2_001 | refinement+screening | W2_igdesign | contacts_ca_lt6_pairs | 7 | count | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_001 | refinement+screening | W2_igdesign | paratope_n | 58 | count | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_001 | refinement+screening | W2_igdesign | n_liability_flags | 0 | count | fewer | computed (run_004 frozen stack) |  | none |
| individual_within_run | W2_001 | refinement+screening | W2_igdesign | h3_editdist_h965 | 8 | edit distance | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_001 | refinement+screening | W2_igdesign | h3_editdist_d12 | 8 | edit distance | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_001 | refinement+screening | W2_igdesign | boltz2_iptm | 0.6889 | dimensionless | higher | computed (run_004 frozen stack) |  | concordance predictor; never averaged with Protenix |
| individual_within_run | W2_001 | refinement+screening | W2_igdesign | boltz2_ab_ag_pair_iptm | 0.4128 | dimensionless | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_002 | screening | W2_igdesign | protenix_best_iptm | 0.7 | dimensionless | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_002 | screening | W2_igdesign | protenix_best_plddt | 88.14 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_002 | screening | W2_igdesign | cdr_h3l3_plddt | 81.32 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_002 | screening | W2_igdesign | epitope_overlap_fraction | 0.1538 | fraction of 26-res 4ZQK PD-L1 mask | higher | computed (run_004 frozen stack) |  | CA&lt;10A, construct i = UniProt-24; structural overlap supports competition hypothesis only |
| individual_within_run | W2_002 | screening | W2_igdesign | contacts_ca_lt6_pairs | 7 | count | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_002 | screening | W2_igdesign | paratope_n | 53 | count | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_002 | screening | W2_igdesign | n_liability_flags | 0 | count | fewer | computed (run_004 frozen stack) |  | none |
| individual_within_run | W2_002 | screening | W2_igdesign | h3_editdist_h965 | 8 | edit distance | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_002 | screening | W2_igdesign | h3_editdist_d12 | 8 | edit distance | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_003 | screening | W2_igdesign | protenix_best_iptm | 0.6853 | dimensionless | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_003 | screening | W2_igdesign | protenix_best_plddt | 87.45 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_003 | screening | W2_igdesign | cdr_h3l3_plddt | 80.09 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_003 | screening | W2_igdesign | epitope_overlap_fraction | 0.1538 | fraction of 26-res 4ZQK PD-L1 mask | higher | computed (run_004 frozen stack) |  | CA&lt;10A, construct i = UniProt-24; structural overlap supports competition hypothesis only |
| individual_within_run | W2_003 | screening | W2_igdesign | contacts_ca_lt6_pairs | 6 | count | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_003 | screening | W2_igdesign | paratope_n | 53 | count | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_003 | screening | W2_igdesign | n_liability_flags | 0 | count | fewer | computed (run_004 frozen stack) |  | none |
| individual_within_run | W2_003 | screening | W2_igdesign | h3_editdist_h965 | 8 | edit distance | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_003 | screening | W2_igdesign | h3_editdist_d12 | 8 | edit distance | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_006 | refinement+screening | W2_igdesign | protenix_best_iptm | 0.8221 | dimensionless | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_006 | refinement+screening | W2_igdesign | protenix_best_plddt | 90.74 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_006 | refinement+screening | W2_igdesign | cdr_h3l3_plddt | 86.26 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_006 | refinement+screening | W2_igdesign | epitope_overlap_fraction | 0.1923 | fraction of 26-res 4ZQK PD-L1 mask | higher | computed (run_004 frozen stack) |  | CA&lt;10A, construct i = UniProt-24; structural overlap supports competition hypothesis only |
| individual_within_run | W2_006 | refinement+screening | W2_igdesign | contacts_ca_lt6_pairs | 7 | count | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_006 | refinement+screening | W2_igdesign | paratope_n | 55 | count | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_006 | refinement+screening | W2_igdesign | n_liability_flags | 0 | count | fewer | computed (run_004 frozen stack) |  | none |
| individual_within_run | W2_006 | refinement+screening | W2_igdesign | h3_editdist_h965 | 8 | edit distance | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_006 | refinement+screening | W2_igdesign | h3_editdist_d12 | 8 | edit distance | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_006 | refinement+screening | W2_igdesign | boltz2_iptm | 0.652 | dimensionless | higher | computed (run_004 frozen stack) |  | concordance predictor; never averaged with Protenix |
| individual_within_run | W2_006 | refinement+screening | W2_igdesign | boltz2_ab_ag_pair_iptm | 0.3569 | dimensionless | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_007 | screening | W2_igdesign | protenix_best_iptm | 0.7046 | dimensionless | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_007 | screening | W2_igdesign | protenix_best_plddt | 88.1 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_007 | screening | W2_igdesign | cdr_h3l3_plddt | 84.02 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_007 | screening | W2_igdesign | epitope_overlap_fraction | 0.8462 | fraction of 26-res 4ZQK PD-L1 mask | higher | computed (run_004 frozen stack) |  | CA&lt;10A, construct i = UniProt-24; structural overlap supports competition hypothesis only |
| individual_within_run | W2_007 | screening | W2_igdesign | contacts_ca_lt6_pairs | 9 | count | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_007 | screening | W2_igdesign | paratope_n | 53 | count | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_007 | screening | W2_igdesign | n_liability_flags | 0 | count | fewer | computed (run_004 frozen stack) |  | none |
| individual_within_run | W2_007 | screening | W2_igdesign | h3_editdist_h965 | 8 | edit distance | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_007 | screening | W2_igdesign | h3_editdist_d12 | 7 | edit distance | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_008 | screening | W2_igdesign | protenix_best_iptm | 0.6523 | dimensionless | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_008 | screening | W2_igdesign | protenix_best_plddt | 86.31 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_008 | screening | W2_igdesign | cdr_h3l3_plddt | 77.12 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_008 | screening | W2_igdesign | epitope_overlap_fraction | 0.9231 | fraction of 26-res 4ZQK PD-L1 mask | higher | computed (run_004 frozen stack) |  | CA&lt;10A, construct i = UniProt-24; structural overlap supports competition hypothesis only |
| individual_within_run | W2_008 | screening | W2_igdesign | contacts_ca_lt6_pairs | 15 | count | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_008 | screening | W2_igdesign | paratope_n | 52 | count | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_008 | screening | W2_igdesign | n_liability_flags | 0 | count | fewer | computed (run_004 frozen stack) |  | none |
| individual_within_run | W2_008 | screening | W2_igdesign | h3_editdist_h965 | 8 | edit distance | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_008 | screening | W2_igdesign | h3_editdist_d12 | 8 | edit distance | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_009 | screening | W2_igdesign | protenix_best_iptm | 0.7154 | dimensionless | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_009 | screening | W2_igdesign | protenix_best_plddt | 88.65 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_009 | screening | W2_igdesign | cdr_h3l3_plddt | 83.68 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_009 | screening | W2_igdesign | epitope_overlap_fraction | 0.8846 | fraction of 26-res 4ZQK PD-L1 mask | higher | computed (run_004 frozen stack) |  | CA&lt;10A, construct i = UniProt-24; structural overlap supports competition hypothesis only |
| individual_within_run | W2_009 | screening | W2_igdesign | contacts_ca_lt6_pairs | 13 | count | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_009 | screening | W2_igdesign | paratope_n | 52 | count | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_009 | screening | W2_igdesign | n_liability_flags | 0 | count | fewer | computed (run_004 frozen stack) |  | none |
| individual_within_run | W2_009 | screening | W2_igdesign | h3_editdist_h965 | 8 | edit distance | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_009 | screening | W2_igdesign | h3_editdist_d12 | 7 | edit distance | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_011 | screening | W2_igdesign | protenix_best_iptm | 0.6933 | dimensionless | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_011 | screening | W2_igdesign | protenix_best_plddt | 87.74 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_011 | screening | W2_igdesign | cdr_h3l3_plddt | 81.63 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_011 | screening | W2_igdesign | epitope_overlap_fraction | 0.7308 | fraction of 26-res 4ZQK PD-L1 mask | higher | computed (run_004 frozen stack) |  | CA&lt;10A, construct i = UniProt-24; structural overlap supports competition hypothesis only |
| individual_within_run | W2_011 | screening | W2_igdesign | contacts_ca_lt6_pairs | 14 | count | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_011 | screening | W2_igdesign | paratope_n | 56 | count | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_011 | screening | W2_igdesign | n_liability_flags | 0 | count | fewer | computed (run_004 frozen stack) |  | none |
| individual_within_run | W2_011 | screening | W2_igdesign | h3_editdist_h965 | 8 | edit distance | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_011 | screening | W2_igdesign | h3_editdist_d12 | 7 | edit distance | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_012 | screening | W2_igdesign | protenix_best_iptm | 0.6837 | dimensionless | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_012 | screening | W2_igdesign | protenix_best_plddt | 87.14 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_012 | screening | W2_igdesign | cdr_h3l3_plddt | 79.06 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_012 | screening | W2_igdesign | epitope_overlap_fraction | 0.9231 | fraction of 26-res 4ZQK PD-L1 mask | higher | computed (run_004 frozen stack) |  | CA&lt;10A, construct i = UniProt-24; structural overlap supports competition hypothesis only |
| individual_within_run | W2_012 | screening | W2_igdesign | contacts_ca_lt6_pairs | 12 | count | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_012 | screening | W2_igdesign | paratope_n | 59 | count | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_012 | screening | W2_igdesign | n_liability_flags | 0 | count | fewer | computed (run_004 frozen stack) |  | none |
| individual_within_run | W2_012 | screening | W2_igdesign | h3_editdist_h965 | 8 | edit distance | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_012 | screening | W2_igdesign | h3_editdist_d12 | 7 | edit distance | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_013 | screening | W2_igdesign | protenix_best_iptm | 0.6691 | dimensionless | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_013 | screening | W2_igdesign | protenix_best_plddt | 86.93 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_013 | screening | W2_igdesign | cdr_h3l3_plddt | 79.29 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_013 | screening | W2_igdesign | epitope_overlap_fraction | 0.9231 | fraction of 26-res 4ZQK PD-L1 mask | higher | computed (run_004 frozen stack) |  | CA&lt;10A, construct i = UniProt-24; structural overlap supports competition hypothesis only |
| individual_within_run | W2_013 | screening | W2_igdesign | contacts_ca_lt6_pairs | 12 | count | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_013 | screening | W2_igdesign | paratope_n | 51 | count | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_013 | screening | W2_igdesign | n_liability_flags | 0 | count | fewer | computed (run_004 frozen stack) |  | none |
| individual_within_run | W2_013 | screening | W2_igdesign | h3_editdist_h965 | 8 | edit distance | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_013 | screening | W2_igdesign | h3_editdist_d12 | 7 | edit distance | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_014 | screening | W2_igdesign | protenix_best_iptm | 0.7955 | dimensionless | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_014 | screening | W2_igdesign | protenix_best_plddt | 90.25 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_014 | screening | W2_igdesign | cdr_h3l3_plddt | 85.16 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_014 | screening | W2_igdesign | epitope_overlap_fraction | 0.1538 | fraction of 26-res 4ZQK PD-L1 mask | higher | computed (run_004 frozen stack) |  | CA&lt;10A, construct i = UniProt-24; structural overlap supports competition hypothesis only |
| individual_within_run | W2_014 | screening | W2_igdesign | contacts_ca_lt6_pairs | 8 | count | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_014 | screening | W2_igdesign | paratope_n | 57 | count | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_014 | screening | W2_igdesign | n_liability_flags | 0 | count | fewer | computed (run_004 frozen stack) |  | none |
| individual_within_run | W2_014 | screening | W2_igdesign | h3_editdist_h965 | 8 | edit distance | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_014 | screening | W2_igdesign | h3_editdist_d12 | 8 | edit distance | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_015 | refinement+screening | W2_igdesign | protenix_best_iptm | 0.798 | dimensionless | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_015 | refinement+screening | W2_igdesign | protenix_best_plddt | 90.17 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_015 | refinement+screening | W2_igdesign | cdr_h3l3_plddt | 84.39 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_015 | refinement+screening | W2_igdesign | epitope_overlap_fraction | 0.1923 | fraction of 26-res 4ZQK PD-L1 mask | higher | computed (run_004 frozen stack) |  | CA&lt;10A, construct i = UniProt-24; structural overlap supports competition hypothesis only |
| individual_within_run | W2_015 | refinement+screening | W2_igdesign | contacts_ca_lt6_pairs | 7 | count | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_015 | refinement+screening | W2_igdesign | paratope_n | 56 | count | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_015 | refinement+screening | W2_igdesign | n_liability_flags | 0 | count | fewer | computed (run_004 frozen stack) |  | none |
| individual_within_run | W2_015 | refinement+screening | W2_igdesign | h3_editdist_h965 | 8 | edit distance | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_015 | refinement+screening | W2_igdesign | h3_editdist_d12 | 8 | edit distance | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_015 | refinement+screening | W2_igdesign | boltz2_iptm | 0.6178 | dimensionless | higher | computed (run_004 frozen stack) |  | concordance predictor; never averaged with Protenix |
| individual_within_run | W2_015 | refinement+screening | W2_igdesign | boltz2_ab_ag_pair_iptm | 0.2388 | dimensionless | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_016 | screening | W2_igdesign | protenix_best_iptm | 0.6527 | dimensionless | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_016 | screening | W2_igdesign | protenix_best_plddt | 87.01 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_016 | screening | W2_igdesign | cdr_h3l3_plddt | 80.75 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_016 | screening | W2_igdesign | epitope_overlap_fraction | 0.0385 | fraction of 26-res 4ZQK PD-L1 mask | higher | computed (run_004 frozen stack) |  | CA&lt;10A, construct i = UniProt-24; structural overlap supports competition hypothesis only |
| individual_within_run | W2_016 | screening | W2_igdesign | contacts_ca_lt6_pairs | 5 | count | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_016 | screening | W2_igdesign | paratope_n | 47 | count | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_016 | screening | W2_igdesign | n_liability_flags | 0 | count | fewer | computed (run_004 frozen stack) |  | none |
| individual_within_run | W2_016 | screening | W2_igdesign | h3_editdist_h965 | 8 | edit distance | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_016 | screening | W2_igdesign | h3_editdist_d12 | 7 | edit distance | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_017 | screening | W2_igdesign | protenix_best_iptm | 0.7057 | dimensionless | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_017 | screening | W2_igdesign | protenix_best_plddt | 88.02 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_017 | screening | W2_igdesign | cdr_h3l3_plddt | 81.49 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_017 | screening | W2_igdesign | epitope_overlap_fraction | 0.0385 | fraction of 26-res 4ZQK PD-L1 mask | higher | computed (run_004 frozen stack) |  | CA&lt;10A, construct i = UniProt-24; structural overlap supports competition hypothesis only |
| individual_within_run | W2_017 | screening | W2_igdesign | contacts_ca_lt6_pairs | 5 | count | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_017 | screening | W2_igdesign | paratope_n | 47 | count | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_017 | screening | W2_igdesign | n_liability_flags | 0 | count | fewer | computed (run_004 frozen stack) |  | none |
| individual_within_run | W2_017 | screening | W2_igdesign | h3_editdist_h965 | 8 | edit distance | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_017 | screening | W2_igdesign | h3_editdist_d12 | 7 | edit distance | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_018 | screening | W2_igdesign | protenix_best_iptm | 0.7754 | dimensionless | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_018 | screening | W2_igdesign | protenix_best_plddt | 89.7 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_018 | screening | W2_igdesign | cdr_h3l3_plddt | 82.67 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_018 | screening | W2_igdesign | epitope_overlap_fraction | 0.1923 | fraction of 26-res 4ZQK PD-L1 mask | higher | computed (run_004 frozen stack) |  | CA&lt;10A, construct i = UniProt-24; structural overlap supports competition hypothesis only |
| individual_within_run | W2_018 | screening | W2_igdesign | contacts_ca_lt6_pairs | 9 | count | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_018 | screening | W2_igdesign | paratope_n | 59 | count | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_018 | screening | W2_igdesign | n_liability_flags | 0 | count | fewer | computed (run_004 frozen stack) |  | none |
| individual_within_run | W2_018 | screening | W2_igdesign | h3_editdist_h965 | 8 | edit distance | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_018 | screening | W2_igdesign | h3_editdist_d12 | 8 | edit distance | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_019 | screening | W2_igdesign | protenix_best_iptm | 0.678 | dimensionless | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_019 | screening | W2_igdesign | protenix_best_plddt | 86.8 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_019 | screening | W2_igdesign | cdr_h3l3_plddt | 77.99 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_019 | screening | W2_igdesign | epitope_overlap_fraction | 0.9231 | fraction of 26-res 4ZQK PD-L1 mask | higher | computed (run_004 frozen stack) |  | CA&lt;10A, construct i = UniProt-24; structural overlap supports competition hypothesis only |
| individual_within_run | W2_019 | screening | W2_igdesign | contacts_ca_lt6_pairs | 12 | count | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_019 | screening | W2_igdesign | paratope_n | 52 | count | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_019 | screening | W2_igdesign | n_liability_flags | 0 | count | fewer | computed (run_004 frozen stack) |  | none |
| individual_within_run | W2_019 | screening | W2_igdesign | h3_editdist_h965 | 8 | edit distance | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_019 | screening | W2_igdesign | h3_editdist_d12 | 7 | edit distance | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_020 | screening | W2_igdesign | protenix_best_iptm | 0.7557 | dimensionless | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_020 | screening | W2_igdesign | protenix_best_plddt | 89.29 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_020 | screening | W2_igdesign | cdr_h3l3_plddt | 81.87 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_020 | screening | W2_igdesign | epitope_overlap_fraction | 0.1923 | fraction of 26-res 4ZQK PD-L1 mask | higher | computed (run_004 frozen stack) |  | CA&lt;10A, construct i = UniProt-24; structural overlap supports competition hypothesis only |
| individual_within_run | W2_020 | screening | W2_igdesign | contacts_ca_lt6_pairs | 7 | count | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_020 | screening | W2_igdesign | paratope_n | 58 | count | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_020 | screening | W2_igdesign | n_liability_flags | 0 | count | fewer | computed (run_004 frozen stack) |  | none |
| individual_within_run | W2_020 | screening | W2_igdesign | h3_editdist_h965 | 8 | edit distance | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_020 | screening | W2_igdesign | h3_editdist_d12 | 8 | edit distance | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_021 | refinement+screening | W2_igdesign | protenix_best_iptm | 0.7997 | dimensionless | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_021 | refinement+screening | W2_igdesign | protenix_best_plddt | 90.2 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_021 | refinement+screening | W2_igdesign | cdr_h3l3_plddt | 85.08 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_021 | refinement+screening | W2_igdesign | epitope_overlap_fraction | 0.1538 | fraction of 26-res 4ZQK PD-L1 mask | higher | computed (run_004 frozen stack) |  | CA&lt;10A, construct i = UniProt-24; structural overlap supports competition hypothesis only |
| individual_within_run | W2_021 | refinement+screening | W2_igdesign | contacts_ca_lt6_pairs | 7 | count | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_021 | refinement+screening | W2_igdesign | paratope_n | 57 | count | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_021 | refinement+screening | W2_igdesign | n_liability_flags | 0 | count | fewer | computed (run_004 frozen stack) |  | none |
| individual_within_run | W2_021 | refinement+screening | W2_igdesign | h3_editdist_h965 | 8 | edit distance | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_021 | refinement+screening | W2_igdesign | h3_editdist_d12 | 8 | edit distance | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_021 | refinement+screening | W2_igdesign | boltz2_iptm | 0.824 | dimensionless | higher | computed (run_004 frozen stack) |  | concordance predictor; never averaged with Protenix |
| individual_within_run | W2_021 | refinement+screening | W2_igdesign | boltz2_ab_ag_pair_iptm | 0.682 | dimensionless | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_022 | screening | W2_igdesign | protenix_best_iptm | 0.7151 | dimensionless | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_022 | screening | W2_igdesign | protenix_best_plddt | 88.41 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_022 | screening | W2_igdesign | cdr_h3l3_plddt | 81.62 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_022 | screening | W2_igdesign | epitope_overlap_fraction | 0.1538 | fraction of 26-res 4ZQK PD-L1 mask | higher | computed (run_004 frozen stack) |  | CA&lt;10A, construct i = UniProt-24; structural overlap supports competition hypothesis only |
| individual_within_run | W2_022 | screening | W2_igdesign | contacts_ca_lt6_pairs | 6 | count | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_022 | screening | W2_igdesign | paratope_n | 54 | count | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_022 | screening | W2_igdesign | n_liability_flags | 0 | count | fewer | computed (run_004 frozen stack) |  | none |
| individual_within_run | W2_022 | screening | W2_igdesign | h3_editdist_h965 | 8 | edit distance | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_022 | screening | W2_igdesign | h3_editdist_d12 | 8 | edit distance | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_024 | screening | W2_igdesign | protenix_best_iptm | 0.7026 | dimensionless | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_024 | screening | W2_igdesign | protenix_best_plddt | 87.95 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_024 | screening | W2_igdesign | cdr_h3l3_plddt | 80.33 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_024 | screening | W2_igdesign | epitope_overlap_fraction | 0.1538 | fraction of 26-res 4ZQK PD-L1 mask | higher | computed (run_004 frozen stack) |  | CA&lt;10A, construct i = UniProt-24; structural overlap supports competition hypothesis only |
| individual_within_run | W2_024 | screening | W2_igdesign | contacts_ca_lt6_pairs | 7 | count | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_024 | screening | W2_igdesign | paratope_n | 55 | count | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_024 | screening | W2_igdesign | n_liability_flags | 0 | count | fewer | computed (run_004 frozen stack) |  | none |
| individual_within_run | W2_024 | screening | W2_igdesign | h3_editdist_h965 | 8 | edit distance | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_024 | screening | W2_igdesign | h3_editdist_d12 | 8 | edit distance | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_025 | screening | W2_igdesign | protenix_best_iptm | 0.7445 | dimensionless | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_025 | screening | W2_igdesign | protenix_best_plddt | 88.94 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_025 | screening | W2_igdesign | cdr_h3l3_plddt | 82.32 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_025 | screening | W2_igdesign | epitope_overlap_fraction | 0.0769 | fraction of 26-res 4ZQK PD-L1 mask | higher | computed (run_004 frozen stack) |  | CA&lt;10A, construct i = UniProt-24; structural overlap supports competition hypothesis only |
| individual_within_run | W2_025 | screening | W2_igdesign | contacts_ca_lt6_pairs | 6 | count | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_025 | screening | W2_igdesign | paratope_n | 54 | count | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_025 | screening | W2_igdesign | n_liability_flags | 0 | count | fewer | computed (run_004 frozen stack) |  | none |
| individual_within_run | W2_025 | screening | W2_igdesign | h3_editdist_h965 | 8 | edit distance | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_025 | screening | W2_igdesign | h3_editdist_d12 | 8 | edit distance | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_026 | screening | W2_igdesign | protenix_best_iptm | 0.6715 | dimensionless | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_026 | screening | W2_igdesign | protenix_best_plddt | 87.05 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_026 | screening | W2_igdesign | cdr_h3l3_plddt | 80.68 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_026 | screening | W2_igdesign | epitope_overlap_fraction | 0.8846 | fraction of 26-res 4ZQK PD-L1 mask | higher | computed (run_004 frozen stack) |  | CA&lt;10A, construct i = UniProt-24; structural overlap supports competition hypothesis only |
| individual_within_run | W2_026 | screening | W2_igdesign | contacts_ca_lt6_pairs | 11 | count | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_026 | screening | W2_igdesign | paratope_n | 53 | count | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_026 | screening | W2_igdesign | n_liability_flags | 0 | count | fewer | computed (run_004 frozen stack) |  | none |
| individual_within_run | W2_026 | screening | W2_igdesign | h3_editdist_h965 | 8 | edit distance | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_026 | screening | W2_igdesign | h3_editdist_d12 | 7 | edit distance | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_028 | screening | W2_igdesign | protenix_best_iptm | 0.692 | dimensionless | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_028 | screening | W2_igdesign | protenix_best_plddt | 87.43 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_028 | screening | W2_igdesign | cdr_h3l3_plddt | 79.7 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_028 | screening | W2_igdesign | epitope_overlap_fraction | 0.8846 | fraction of 26-res 4ZQK PD-L1 mask | higher | computed (run_004 frozen stack) |  | CA&lt;10A, construct i = UniProt-24; structural overlap supports competition hypothesis only |
| individual_within_run | W2_028 | screening | W2_igdesign | contacts_ca_lt6_pairs | 12 | count | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_028 | screening | W2_igdesign | paratope_n | 54 | count | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_028 | screening | W2_igdesign | n_liability_flags | 0 | count | fewer | computed (run_004 frozen stack) |  | none |
| individual_within_run | W2_028 | screening | W2_igdesign | h3_editdist_h965 | 8 | edit distance | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_028 | screening | W2_igdesign | h3_editdist_d12 | 7 | edit distance | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_029 | screening | W2_igdesign | protenix_best_iptm | 0.6988 | dimensionless | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_029 | screening | W2_igdesign | protenix_best_plddt | 88.09 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_029 | screening | W2_igdesign | cdr_h3l3_plddt | 82.07 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_029 | screening | W2_igdesign | epitope_overlap_fraction | 0.9231 | fraction of 26-res 4ZQK PD-L1 mask | higher | computed (run_004 frozen stack) |  | CA&lt;10A, construct i = UniProt-24; structural overlap supports competition hypothesis only |
| individual_within_run | W2_029 | screening | W2_igdesign | contacts_ca_lt6_pairs | 11 | count | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_029 | screening | W2_igdesign | paratope_n | 53 | count | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_029 | screening | W2_igdesign | n_liability_flags | 0 | count | fewer | computed (run_004 frozen stack) |  | none |
| individual_within_run | W2_029 | screening | W2_igdesign | h3_editdist_h965 | 8 | edit distance | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_029 | screening | W2_igdesign | h3_editdist_d12 | 7 | edit distance | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_030 | screening | W2_igdesign | protenix_best_iptm | 0.7565 | dimensionless | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_030 | screening | W2_igdesign | protenix_best_plddt | 89.36 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_030 | screening | W2_igdesign | cdr_h3l3_plddt | 83.2 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_030 | screening | W2_igdesign | epitope_overlap_fraction | 0.1923 | fraction of 26-res 4ZQK PD-L1 mask | higher | computed (run_004 frozen stack) |  | CA&lt;10A, construct i = UniProt-24; structural overlap supports competition hypothesis only |
| individual_within_run | W2_030 | screening | W2_igdesign | contacts_ca_lt6_pairs | 7 | count | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_030 | screening | W2_igdesign | paratope_n | 48 | count | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_030 | screening | W2_igdesign | n_liability_flags | 0 | count | fewer | computed (run_004 frozen stack) |  | none |
| individual_within_run | W2_030 | screening | W2_igdesign | h3_editdist_h965 | 8 | edit distance | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | W2_030 | screening | W2_igdesign | h3_editdist_d12 | 8 | edit distance | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_000 | screening | W3_diffab | protenix_best_iptm | 0.6663 | dimensionless | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_000 | screening | W3_diffab | protenix_best_plddt | 88.24 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_000 | screening | W3_diffab | cdr_h3l3_plddt | 89.0 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_000 | screening | W3_diffab | epitope_overlap_fraction | 0.1154 | fraction of 26-res 4ZQK PD-L1 mask | higher | computed (run_004 frozen stack) |  | CA&lt;10A, construct i = UniProt-24; structural overlap supports competition hypothesis only |
| individual_within_run | w3_diffab_000 | screening | W3_diffab | contacts_ca_lt6_pairs | 8 | count | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_000 | screening | W3_diffab | paratope_n | 36 | count | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_000 | screening | W3_diffab | n_liability_flags | 0 | count | fewer | computed (run_004 frozen stack) |  | none |
| individual_within_run | w3_diffab_000 | screening | W3_diffab | h3_editdist_h965 | 8 | edit distance | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_000 | screening | W3_diffab | h3_editdist_d12 | 7 | edit distance | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_003 | screening | W3_diffab | protenix_best_iptm | 0.6052 | dimensionless | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_003 | screening | W3_diffab | protenix_best_plddt | 87.26 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_003 | screening | W3_diffab | cdr_h3l3_plddt | 87.72 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_003 | screening | W3_diffab | epitope_overlap_fraction | 0.0 | fraction of 26-res 4ZQK PD-L1 mask | higher | computed (run_004 frozen stack) |  | CA&lt;10A, construct i = UniProt-24; structural overlap supports competition hypothesis only |
| individual_within_run | w3_diffab_003 | screening | W3_diffab | contacts_ca_lt6_pairs | 5 | count | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_003 | screening | W3_diffab | paratope_n | 38 | count | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_003 | screening | W3_diffab | n_liability_flags | 0 | count | fewer | computed (run_004 frozen stack) |  | none |
| individual_within_run | w3_diffab_003 | screening | W3_diffab | h3_editdist_h965 | 6 | edit distance | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_003 | screening | W3_diffab | h3_editdist_d12 | 6 | edit distance | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_004 | screening | W3_diffab | protenix_best_iptm | 0.665 | dimensionless | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_004 | screening | W3_diffab | protenix_best_plddt | 87.72 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_004 | screening | W3_diffab | cdr_h3l3_plddt | 84.55 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_004 | screening | W3_diffab | epitope_overlap_fraction | 0.0 | fraction of 26-res 4ZQK PD-L1 mask | higher | computed (run_004 frozen stack) |  | CA&lt;10A, construct i = UniProt-24; structural overlap supports competition hypothesis only |
| individual_within_run | w3_diffab_004 | screening | W3_diffab | contacts_ca_lt6_pairs | 8 | count | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_004 | screening | W3_diffab | paratope_n | 34 | count | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_004 | screening | W3_diffab | n_liability_flags | 0 | count | fewer | computed (run_004 frozen stack) |  | none |
| individual_within_run | w3_diffab_004 | screening | W3_diffab | h3_editdist_h965 | 6 | edit distance | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_004 | screening | W3_diffab | h3_editdist_d12 | 5 | edit distance | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_006 | screening | W3_diffab | protenix_best_iptm | 0.6357 | dimensionless | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_006 | screening | W3_diffab | protenix_best_plddt | 86.41 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_006 | screening | W3_diffab | cdr_h3l3_plddt | 83.53 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_006 | screening | W3_diffab | epitope_overlap_fraction | 0.1923 | fraction of 26-res 4ZQK PD-L1 mask | higher | computed (run_004 frozen stack) |  | CA&lt;10A, construct i = UniProt-24; structural overlap supports competition hypothesis only |
| individual_within_run | w3_diffab_006 | screening | W3_diffab | contacts_ca_lt6_pairs | 9 | count | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_006 | screening | W3_diffab | paratope_n | 42 | count | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_006 | screening | W3_diffab | n_liability_flags | 1 | count | fewer | computed (run_004 frozen stack) |  | met_oxidation:H3:7 |
| individual_within_run | w3_diffab_006 | screening | W3_diffab | h3_editdist_h965 | 9 | edit distance | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_006 | screening | W3_diffab | h3_editdist_d12 | 8 | edit distance | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_007 | screening | W3_diffab | protenix_best_iptm | 0.6339 | dimensionless | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_007 | screening | W3_diffab | protenix_best_plddt | 86.6 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_007 | screening | W3_diffab | cdr_h3l3_plddt | 85.73 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_007 | screening | W3_diffab | epitope_overlap_fraction | 0.0769 | fraction of 26-res 4ZQK PD-L1 mask | higher | computed (run_004 frozen stack) |  | CA&lt;10A, construct i = UniProt-24; structural overlap supports competition hypothesis only |
| individual_within_run | w3_diffab_007 | screening | W3_diffab | contacts_ca_lt6_pairs | 3 | count | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_007 | screening | W3_diffab | paratope_n | 30 | count | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_007 | screening | W3_diffab | n_liability_flags | 0 | count | fewer | computed (run_004 frozen stack) |  | none |
| individual_within_run | w3_diffab_007 | screening | W3_diffab | h3_editdist_h965 | 5 | edit distance | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_007 | screening | W3_diffab | h3_editdist_d12 | 6 | edit distance | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_009 | screening | W3_diffab | protenix_best_iptm | 0.628 | dimensionless | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_009 | screening | W3_diffab | protenix_best_plddt | 87.39 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_009 | screening | W3_diffab | cdr_h3l3_plddt | 84.97 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_009 | screening | W3_diffab | epitope_overlap_fraction | 0.0 | fraction of 26-res 4ZQK PD-L1 mask | higher | computed (run_004 frozen stack) |  | CA&lt;10A, construct i = UniProt-24; structural overlap supports competition hypothesis only |
| individual_within_run | w3_diffab_009 | screening | W3_diffab | contacts_ca_lt6_pairs | 8 | count | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_009 | screening | W3_diffab | paratope_n | 36 | count | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_009 | screening | W3_diffab | n_liability_flags | 0 | count | fewer | computed (run_004 frozen stack) |  | none |
| individual_within_run | w3_diffab_009 | screening | W3_diffab | h3_editdist_h965 | 7 | edit distance | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_009 | screening | W3_diffab | h3_editdist_d12 | 6 | edit distance | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_010 | refinement+screening | W3_diffab | protenix_best_iptm | 0.6674 | dimensionless | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_010 | refinement+screening | W3_diffab | protenix_best_plddt | 88.46 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_010 | refinement+screening | W3_diffab | cdr_h3l3_plddt | 90.09 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_010 | refinement+screening | W3_diffab | epitope_overlap_fraction | 0.0 | fraction of 26-res 4ZQK PD-L1 mask | higher | computed (run_004 frozen stack) |  | CA&lt;10A, construct i = UniProt-24; structural overlap supports competition hypothesis only |
| individual_within_run | w3_diffab_010 | refinement+screening | W3_diffab | contacts_ca_lt6_pairs | 4 | count | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_010 | refinement+screening | W3_diffab | paratope_n | 20 | count | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_010 | refinement+screening | W3_diffab | n_liability_flags | 0 | count | fewer | computed (run_004 frozen stack) |  | none |
| individual_within_run | w3_diffab_010 | refinement+screening | W3_diffab | h3_editdist_h965 | 6 | edit distance | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_010 | refinement+screening | W3_diffab | h3_editdist_d12 | 6 | edit distance | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_010 | refinement+screening | W3_diffab | boltz2_iptm | 0.7071 | dimensionless | higher | computed (run_004 frozen stack) |  | concordance predictor; never averaged with Protenix |
| individual_within_run | w3_diffab_010 | refinement+screening | W3_diffab | boltz2_ab_ag_pair_iptm | 0.4427 | dimensionless | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_011 | screening | W3_diffab | protenix_best_iptm | 0.6255 | dimensionless | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_011 | screening | W3_diffab | protenix_best_plddt | 86.48 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_011 | screening | W3_diffab | cdr_h3l3_plddt | 82.18 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_011 | screening | W3_diffab | epitope_overlap_fraction | 0.1923 | fraction of 26-res 4ZQK PD-L1 mask | higher | computed (run_004 frozen stack) |  | CA&lt;10A, construct i = UniProt-24; structural overlap supports competition hypothesis only |
| individual_within_run | w3_diffab_011 | screening | W3_diffab | contacts_ca_lt6_pairs | 9 | count | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_011 | screening | W3_diffab | paratope_n | 46 | count | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_011 | screening | W3_diffab | n_liability_flags | 0 | count | fewer | computed (run_004 frozen stack) |  | none |
| individual_within_run | w3_diffab_011 | screening | W3_diffab | h3_editdist_h965 | 7 | edit distance | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_011 | screening | W3_diffab | h3_editdist_d12 | 6 | edit distance | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_012 | screening | W3_diffab | protenix_best_iptm | 0.6539 | dimensionless | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_012 | screening | W3_diffab | protenix_best_plddt | 87.53 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_012 | screening | W3_diffab | cdr_h3l3_plddt | 84.83 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_012 | screening | W3_diffab | epitope_overlap_fraction | 0.1538 | fraction of 26-res 4ZQK PD-L1 mask | higher | computed (run_004 frozen stack) |  | CA&lt;10A, construct i = UniProt-24; structural overlap supports competition hypothesis only |
| individual_within_run | w3_diffab_012 | screening | W3_diffab | contacts_ca_lt6_pairs | 10 | count | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_012 | screening | W3_diffab | paratope_n | 39 | count | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_012 | screening | W3_diffab | n_liability_flags | 1 | count | fewer | computed (run_004 frozen stack) |  | met_oxidation:H3:7 |
| individual_within_run | w3_diffab_012 | screening | W3_diffab | h3_editdist_h965 | 7 | edit distance | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_012 | screening | W3_diffab | h3_editdist_d12 | 6 | edit distance | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_013 | screening | W3_diffab | protenix_best_iptm | 0.6017 | dimensionless | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_013 | screening | W3_diffab | protenix_best_plddt | 86.11 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_013 | screening | W3_diffab | cdr_h3l3_plddt | 84.36 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_013 | screening | W3_diffab | epitope_overlap_fraction | 0.0769 | fraction of 26-res 4ZQK PD-L1 mask | higher | computed (run_004 frozen stack) |  | CA&lt;10A, construct i = UniProt-24; structural overlap supports competition hypothesis only |
| individual_within_run | w3_diffab_013 | screening | W3_diffab | contacts_ca_lt6_pairs | 3 | count | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_013 | screening | W3_diffab | paratope_n | 27 | count | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_013 | screening | W3_diffab | n_liability_flags | 0 | count | fewer | computed (run_004 frozen stack) |  | none |
| individual_within_run | w3_diffab_013 | screening | W3_diffab | h3_editdist_h965 | 7 | edit distance | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_013 | screening | W3_diffab | h3_editdist_d12 | 6 | edit distance | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_015 | screening | W3_diffab | protenix_best_iptm | 0.6296 | dimensionless | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_015 | screening | W3_diffab | protenix_best_plddt | 87.59 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_015 | screening | W3_diffab | cdr_h3l3_plddt | 87.22 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_015 | screening | W3_diffab | epitope_overlap_fraction | 0.1538 | fraction of 26-res 4ZQK PD-L1 mask | higher | computed (run_004 frozen stack) |  | CA&lt;10A, construct i = UniProt-24; structural overlap supports competition hypothesis only |
| individual_within_run | w3_diffab_015 | screening | W3_diffab | contacts_ca_lt6_pairs | 6 | count | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_015 | screening | W3_diffab | paratope_n | 36 | count | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_015 | screening | W3_diffab | n_liability_flags | 0 | count | fewer | computed (run_004 frozen stack) |  | none |
| individual_within_run | w3_diffab_015 | screening | W3_diffab | h3_editdist_h965 | 6 | edit distance | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_015 | screening | W3_diffab | h3_editdist_d12 | 6 | edit distance | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_016 | screening | W3_diffab | protenix_best_iptm | 0.5684 | dimensionless | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_016 | screening | W3_diffab | protenix_best_plddt | 86.4 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_016 | screening | W3_diffab | cdr_h3l3_plddt | 83.97 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_016 | screening | W3_diffab | epitope_overlap_fraction | 0.1154 | fraction of 26-res 4ZQK PD-L1 mask | higher | computed (run_004 frozen stack) |  | CA&lt;10A, construct i = UniProt-24; structural overlap supports competition hypothesis only |
| individual_within_run | w3_diffab_016 | screening | W3_diffab | contacts_ca_lt6_pairs | 10 | count | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_016 | screening | W3_diffab | paratope_n | 34 | count | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_016 | screening | W3_diffab | n_liability_flags | 0 | count | fewer | computed (run_004 frozen stack) |  | none |
| individual_within_run | w3_diffab_016 | screening | W3_diffab | h3_editdist_h965 | 5 | edit distance | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_016 | screening | W3_diffab | h3_editdist_d12 | 5 | edit distance | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_017 | screening | W3_diffab | protenix_best_iptm | 0.6664 | dimensionless | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_017 | screening | W3_diffab | protenix_best_plddt | 87.92 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_017 | screening | W3_diffab | cdr_h3l3_plddt | 84.42 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_017 | screening | W3_diffab | epitope_overlap_fraction | 0.1923 | fraction of 26-res 4ZQK PD-L1 mask | higher | computed (run_004 frozen stack) |  | CA&lt;10A, construct i = UniProt-24; structural overlap supports competition hypothesis only |
| individual_within_run | w3_diffab_017 | screening | W3_diffab | contacts_ca_lt6_pairs | 10 | count | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_017 | screening | W3_diffab | paratope_n | 39 | count | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_017 | screening | W3_diffab | n_liability_flags | 0 | count | fewer | computed (run_004 frozen stack) |  | none |
| individual_within_run | w3_diffab_017 | screening | W3_diffab | h3_editdist_h965 | 6 | edit distance | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_017 | screening | W3_diffab | h3_editdist_d12 | 6 | edit distance | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_018 | screening | W3_diffab | protenix_best_iptm | 0.6298 | dimensionless | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_018 | screening | W3_diffab | protenix_best_plddt | 86.62 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_018 | screening | W3_diffab | cdr_h3l3_plddt | 83.8 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_018 | screening | W3_diffab | epitope_overlap_fraction | 0.1923 | fraction of 26-res 4ZQK PD-L1 mask | higher | computed (run_004 frozen stack) |  | CA&lt;10A, construct i = UniProt-24; structural overlap supports competition hypothesis only |
| individual_within_run | w3_diffab_018 | screening | W3_diffab | contacts_ca_lt6_pairs | 11 | count | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_018 | screening | W3_diffab | paratope_n | 41 | count | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_018 | screening | W3_diffab | n_liability_flags | 0 | count | fewer | computed (run_004 frozen stack) |  | none |
| individual_within_run | w3_diffab_018 | screening | W3_diffab | h3_editdist_h965 | 7 | edit distance | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_018 | screening | W3_diffab | h3_editdist_d12 | 6 | edit distance | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_019 | refinement+screening | W3_diffab | protenix_best_iptm | 0.7326 | dimensionless | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_019 | refinement+screening | W3_diffab | protenix_best_plddt | 90.46 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_019 | refinement+screening | W3_diffab | cdr_h3l3_plddt | 90.38 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_019 | refinement+screening | W3_diffab | epitope_overlap_fraction | 0.1538 | fraction of 26-res 4ZQK PD-L1 mask | higher | computed (run_004 frozen stack) |  | CA&lt;10A, construct i = UniProt-24; structural overlap supports competition hypothesis only |
| individual_within_run | w3_diffab_019 | refinement+screening | W3_diffab | contacts_ca_lt6_pairs | 9 | count | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_019 | refinement+screening | W3_diffab | paratope_n | 39 | count | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_019 | refinement+screening | W3_diffab | n_liability_flags | 0 | count | fewer | computed (run_004 frozen stack) |  | none |
| individual_within_run | w3_diffab_019 | refinement+screening | W3_diffab | h3_editdist_h965 | 7 | edit distance | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_019 | refinement+screening | W3_diffab | h3_editdist_d12 | 6 | edit distance | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_019 | refinement+screening | W3_diffab | boltz2_iptm | 0.6764 | dimensionless | higher | computed (run_004 frozen stack) |  | concordance predictor; never averaged with Protenix |
| individual_within_run | w3_diffab_019 | refinement+screening | W3_diffab | boltz2_ab_ag_pair_iptm | 0.3438 | dimensionless | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_020 | screening | W3_diffab | protenix_best_iptm | 0.6208 | dimensionless | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_020 | screening | W3_diffab | protenix_best_plddt | 86.57 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_020 | screening | W3_diffab | cdr_h3l3_plddt | 85.06 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_020 | screening | W3_diffab | epitope_overlap_fraction | 0.0 | fraction of 26-res 4ZQK PD-L1 mask | higher | computed (run_004 frozen stack) |  | CA&lt;10A, construct i = UniProt-24; structural overlap supports competition hypothesis only |
| individual_within_run | w3_diffab_020 | screening | W3_diffab | contacts_ca_lt6_pairs | 9 | count | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_020 | screening | W3_diffab | paratope_n | 34 | count | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_020 | screening | W3_diffab | n_liability_flags | 0 | count | fewer | computed (run_004 frozen stack) |  | none |
| individual_within_run | w3_diffab_020 | screening | W3_diffab | h3_editdist_h965 | 6 | edit distance | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_020 | screening | W3_diffab | h3_editdist_d12 | 6 | edit distance | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_021 | screening | W3_diffab | protenix_best_iptm | 0.6388 | dimensionless | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_021 | screening | W3_diffab | protenix_best_plddt | 86.63 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_021 | screening | W3_diffab | cdr_h3l3_plddt | 86.67 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_021 | screening | W3_diffab | epitope_overlap_fraction | 0.1923 | fraction of 26-res 4ZQK PD-L1 mask | higher | computed (run_004 frozen stack) |  | CA&lt;10A, construct i = UniProt-24; structural overlap supports competition hypothesis only |
| individual_within_run | w3_diffab_021 | screening | W3_diffab | contacts_ca_lt6_pairs | 10 | count | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_021 | screening | W3_diffab | paratope_n | 40 | count | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_021 | screening | W3_diffab | n_liability_flags | 0 | count | fewer | computed (run_004 frozen stack) |  | none |
| individual_within_run | w3_diffab_021 | screening | W3_diffab | h3_editdist_h965 | 6 | edit distance | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_021 | screening | W3_diffab | h3_editdist_d12 | 5 | edit distance | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_022 | screening | W3_diffab | protenix_best_iptm | 0.6292 | dimensionless | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_022 | screening | W3_diffab | protenix_best_plddt | 86.56 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_022 | screening | W3_diffab | cdr_h3l3_plddt | 85.11 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_022 | screening | W3_diffab | epitope_overlap_fraction | 0.1923 | fraction of 26-res 4ZQK PD-L1 mask | higher | computed (run_004 frozen stack) |  | CA&lt;10A, construct i = UniProt-24; structural overlap supports competition hypothesis only |
| individual_within_run | w3_diffab_022 | screening | W3_diffab | contacts_ca_lt6_pairs | 8 | count | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_022 | screening | W3_diffab | paratope_n | 41 | count | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_022 | screening | W3_diffab | n_liability_flags | 0 | count | fewer | computed (run_004 frozen stack) |  | none |
| individual_within_run | w3_diffab_022 | screening | W3_diffab | h3_editdist_h965 | 8 | edit distance | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_022 | screening | W3_diffab | h3_editdist_d12 | 7 | edit distance | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_023 | refinement+screening | W3_diffab | protenix_best_iptm | 0.7112 | dimensionless | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_023 | refinement+screening | W3_diffab | protenix_best_plddt | 88.96 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_023 | refinement+screening | W3_diffab | cdr_h3l3_plddt | 88.58 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_023 | refinement+screening | W3_diffab | epitope_overlap_fraction | 0.2308 | fraction of 26-res 4ZQK PD-L1 mask | higher | computed (run_004 frozen stack) |  | CA&lt;10A, construct i = UniProt-24; structural overlap supports competition hypothesis only |
| individual_within_run | w3_diffab_023 | refinement+screening | W3_diffab | contacts_ca_lt6_pairs | 9 | count | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_023 | refinement+screening | W3_diffab | paratope_n | 46 | count | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_023 | refinement+screening | W3_diffab | n_liability_flags | 1 | count | fewer | computed (run_004 frozen stack) |  | deamidation:L3:NS:4 |
| individual_within_run | w3_diffab_023 | refinement+screening | W3_diffab | h3_editdist_h965 | 7 | edit distance | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_023 | refinement+screening | W3_diffab | h3_editdist_d12 | 6 | edit distance | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_023 | refinement+screening | W3_diffab | boltz2_iptm | 0.6558 | dimensionless | higher | computed (run_004 frozen stack) |  | concordance predictor; never averaged with Protenix |
| individual_within_run | w3_diffab_023 | refinement+screening | W3_diffab | boltz2_ab_ag_pair_iptm | 0.3071 | dimensionless | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_024 | screening | W3_diffab | protenix_best_iptm | 0.6494 | dimensionless | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_024 | screening | W3_diffab | protenix_best_plddt | 87.03 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_024 | screening | W3_diffab | cdr_h3l3_plddt | 86.47 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_024 | screening | W3_diffab | epitope_overlap_fraction | 0.0385 | fraction of 26-res 4ZQK PD-L1 mask | higher | computed (run_004 frozen stack) |  | CA&lt;10A, construct i = UniProt-24; structural overlap supports competition hypothesis only |
| individual_within_run | w3_diffab_024 | screening | W3_diffab | contacts_ca_lt6_pairs | 2 | count | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_024 | screening | W3_diffab | paratope_n | 21 | count | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_024 | screening | W3_diffab | n_liability_flags | 0 | count | fewer | computed (run_004 frozen stack) |  | none |
| individual_within_run | w3_diffab_024 | screening | W3_diffab | h3_editdist_h965 | 6 | edit distance | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_024 | screening | W3_diffab | h3_editdist_d12 | 5 | edit distance | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_025 | refinement+screening | W3_diffab | protenix_best_iptm | 0.8073 | dimensionless | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_025 | refinement+screening | W3_diffab | protenix_best_plddt | 92.22 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_025 | refinement+screening | W3_diffab | cdr_h3l3_plddt | 94.96 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_025 | refinement+screening | W3_diffab | epitope_overlap_fraction | 0.1154 | fraction of 26-res 4ZQK PD-L1 mask | higher | computed (run_004 frozen stack) |  | CA&lt;10A, construct i = UniProt-24; structural overlap supports competition hypothesis only |
| individual_within_run | w3_diffab_025 | refinement+screening | W3_diffab | contacts_ca_lt6_pairs | 10 | count | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_025 | refinement+screening | W3_diffab | paratope_n | 37 | count | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_025 | refinement+screening | W3_diffab | n_liability_flags | 1 | count | fewer | computed (run_004 frozen stack) |  | deamidation:L3:NS:5 |
| individual_within_run | w3_diffab_025 | refinement+screening | W3_diffab | h3_editdist_h965 | 8 | edit distance | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_025 | refinement+screening | W3_diffab | h3_editdist_d12 | 7 | edit distance | higher | computed (run_004 frozen stack) |  |  |
| individual_within_run | w3_diffab_025 | refinement+screening | W3_diffab | boltz2_iptm | 0.6407 | dimensionless | higher | computed (run_004 frozen stack) |  | concordance predictor; never averaged with Protenix |
| individual_within_run | w3_diffab_025 | refinement+screening | W3_diffab | boltz2_ab_ag_pair_iptm | 0.2961 | dimensionless | higher | computed (run_004 frozen stack) |  |  |
| comparator_within_run | comparator_H965 | refinement+screening | comparator | protenix_best_iptm | 0.6501 | dimensionless | higher | computed (run_004 frozen stack) |  |  |
| comparator_within_run | comparator_H965 | refinement+screening | comparator | protenix_best_plddt | 87.47 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| comparator_within_run | comparator_H965 | refinement+screening | comparator | cdr_h3l3_plddt | 90.25 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| comparator_within_run | comparator_H965 | refinement+screening | comparator | epitope_overlap_fraction | 0.0769 | fraction of 26-res 4ZQK PD-L1 mask | higher | computed (run_004 frozen stack) |  | CA&lt;10A, construct i = UniProt-24; structural overlap supports competition hypothesis only |
| comparator_within_run | comparator_H965 | refinement+screening | comparator | contacts_ca_lt6_pairs | 10 | count | higher | computed (run_004 frozen stack) |  |  |
| comparator_within_run | comparator_H965 | refinement+screening | comparator | paratope_n | 45 | count | higher | computed (run_004 frozen stack) |  |  |
| comparator_within_run | comparator_H965 | refinement+screening | comparator | boltz2_iptm | 0.7502 | dimensionless | higher | computed (run_004 frozen stack) |  | concordance predictor; never averaged with Protenix |
| comparator_within_run | comparator_H965 | refinement+screening | comparator | boltz2_ab_ag_pair_iptm | 0.5312 | dimensionless | higher | computed (run_004 frozen stack) |  |  |
| comparator_within_run | comparator_D12 | refinement+screening | comparator | protenix_best_iptm | 0.6154 | dimensionless | higher | computed (run_004 frozen stack) |  |  |
| comparator_within_run | comparator_D12 | refinement+screening | comparator | protenix_best_plddt | 87.1 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| comparator_within_run | comparator_D12 | refinement+screening | comparator | cdr_h3l3_plddt | 86.62 | pLDDT | higher | computed (run_004 frozen stack) |  |  |
| comparator_within_run | comparator_D12 | refinement+screening | comparator | epitope_overlap_fraction | 0.0385 | fraction of 26-res 4ZQK PD-L1 mask | higher | computed (run_004 frozen stack) |  | CA&lt;10A, construct i = UniProt-24; structural overlap supports competition hypothesis only |
| comparator_within_run | comparator_D12 | refinement+screening | comparator | contacts_ca_lt6_pairs | 6 | count | higher | computed (run_004 frozen stack) |  |  |
| comparator_within_run | comparator_D12 | refinement+screening | comparator | paratope_n | 33 | count | higher | computed (run_004 frozen stack) |  |  |
| comparator_within_run | comparator_D12 | refinement+screening | comparator | boltz2_iptm | 0.8512 | dimensionless | higher | computed (run_004 frozen stack) |  | concordance predictor; never averaged with Protenix |
| comparator_within_run | comparator_D12 | refinement+screening | comparator | boltz2_ab_ag_pair_iptm | 0.7075 | dimensionless | higher | computed (run_004 frozen stack) |  |  |
| comparator_published_individual | H965 | published | n/a | KD_SP | 81.6 | nM | lower | source_reported | Nat Commun s41467-025-67361-9 / PMC12815924 (tFold-Ag structure-driven workflow, online Dec 2025), Supplementary Table 7 | individual published SPR evidence; transfers to no run_004 candidate |
| comparator_published_individual | H965 | published | n/a | SPR_competition_with_PD-L1 | qualitative decrease in RU with PD-L1 | qualitative | n/a | source_reported | Nat Commun s41467-025-67361-9 / PMC12815924 (tFold-Ag structure-driven workflow, online Dec 2025), SPR competition assay | qualitative only |
| screening_panel_published | PD1_panel_745 | published panel | n/a | AUROC | 0.76 | dimensionless | higher | source_reported | Nat Commun s41467-025-67361-9 / PMC12815924 (tFold-Ag structure-driven workflow, online Dec 2025), virtual-screening panel (745 antibodies, 27 positives) | panel-level endpoint; run_004 computed counterpart not_evaluated (no labelled panel available locally; one candidate cannot yield an AUROC) |
| screening_panel_published | PD1_panel_745 | published panel | n/a | EF1% | 7.41 | enrichment factor | higher | source_reported | Nat Commun s41467-025-67361-9 / PMC12815924 (tFold-Ag structure-driven workflow, online Dec 2025), top-1% selection (7 selected, 2 positives) | same 745-antibody panel; run_004 computed counterpart not_evaluated |
| screening_panel_published | PD1_design_campaign | published campaign analysis | n/a | campaign_AUC | 0.95 | dimensionless | higher | source_reported | Nat Commun s41467-025-67361-9 / PMC12815924 (tFold-Ag structure-driven workflow, online Dec 2025), designed-antibody discrimination (design campaign) | distinct from the 745-panel AUROC 0.76; must not be substituted; run_004 counterpart not_evaluated |
| reconstruction_published | SAbDab-22-DesignAb | published aggregate | n/a | CDR_H3_AAR | 0.317 | fraction | higher | source_reported | Nat Commun s41467-025-67361-9 / PMC12815924 (tFold-Ag structure-driven workflow, online Dec 2025), epitope-informed CDR-H3 recovery aggregate (SAbDab-22-DesignAb) | aggregate reconstruction endpoint; not H965-specific; not an affinity metric; run_004 counterpart not_evaluated (no declared reconstruction dataset; G2 not executed) |
| historical_context | fresh_mab_campaign_20261120T071458Z | prior campaign summary | prior | context_reference | W2/W3 62-candidate campaign | n/a | n/a | artifact_observed | /home/boltzmann10/MONOCLONAL_SUBAGENT/fresh_mab_campaign_20261120T071458Z/task_003_pd1_framework_guided_cdr_design/runs/report.md sha256=6194f2e8034702058d6968f2704c5474d75e1beff87e10545bc6cbd9e632a359 | differs from run_004 seeds/protocols; not pooled; sha re-verified at read time |
| historical_context | repo runs 001-003 | repo comparison | prior | context_reference | PD1T3-* candidates (RF-Antibody/AgCDR-DiffAb+AntiBMPNN routes) | n/a | n/a | artifact_observed | /home/boltzmann10/new_agent_science_env/science-environments/environments/antibody_design/benchmark/monoclonal_antibody_design/task_003_pd1_framework_guided_cdr_design/comparison.md sha256=FILE-MISSING | MISSING PATH - check |


</details>


[Evaluation guide](../../README.md).
