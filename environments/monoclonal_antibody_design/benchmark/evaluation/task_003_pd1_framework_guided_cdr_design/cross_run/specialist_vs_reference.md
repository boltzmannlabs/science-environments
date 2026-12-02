# Task 3: Antibody specialist vs reference — pd1 framework guided cdr design

Task **3** · 4 Agent Scientist and 1 specialist scientific records · 5 linked chat records. Repeated tables and chat views retain their identities and are not counted as independent experiments.

[Published reference and metric definitions](../../../definitions/task_003_pd1_framework_guided_cdr_design/reference.md).

[Agent Scientist vs reference](agent_scientist_vs_reference.md) · [Antibody specialist vs reference](specialist_vs_reference.md) · [Agent Scientist vs antibody specialist](agent_scientist_vs_specialist.md)

## Best verified specialist results

**W2_006**: Protenix best ipTM **0.8221** versus matched control 0.6501 0-1 — **26.46% favorable score change**. Protenix candidate versus H965 under the same evaluation stack.

The highlighted result is metric-specific. The complete tables below include every available specialist workflow and saved revision; distinct protocols have separate leaders.

| Candidate | Metric | Matched reference | Specialist result | Candidate − reference | Favorable change |
|---|---|---|---|---|---|
| W2_006 | Protenix best ipTM (0-1) | 0.6501 | 0.8221 | +0.172 | 26.46% |

## Runs included

| Run / evidence record | Mode | Recorded status | Evidence type | Files |
|---|---|---|---|---|
| run_005_specialist_20261130 | specialist | completed | scientific record | [run](../../../../runs/task_003_pd1_framework_guided_cdr_design/run_005_specialist_20261130/run.json) · [config](../../../../config/tasks/task_003_pd1_framework_guided_cdr_design/run_005_specialist_20261130.json) · [results](../../../../results/task_003_pd1_framework_guided_cdr_design/run_005_specialist_20261130/REPORT.md) |
| run_008_antibmpnn_igdesign_diffab_specialist_20261119 | specialist | partial | chat: task3_1_subagent | [run](../../../../runs/task_003_pd1_framework_guided_cdr_design/run_008_antibmpnn_igdesign_diffab_specialist_20261119/run.json) · [config](../../../../config/tasks/task_003_pd1_framework_guided_cdr_design/run_008_antibmpnn_igdesign_diffab_specialist_20261119.json) · [results](../../../../results/task_003_pd1_framework_guided_cdr_design/run_008_antibmpnn_igdesign_diffab_specialist_20261119/REPORT.md) |
| run_009_protenix_boltz2_review_specialist_20261120 | specialist | partial | chat: task3_1_subagent_v2 | [run](../../../../runs/task_003_pd1_framework_guided_cdr_design/run_009_protenix_boltz2_review_specialist_20261120/run.json) · [config](../../../../config/tasks/task_003_pd1_framework_guided_cdr_design/run_009_protenix_boltz2_review_specialist_20261120.json) · [results](../../../../results/task_003_pd1_framework_guided_cdr_design/run_009_protenix_boltz2_review_specialist_20261120/REPORT.md) |
| run_010_diffab_igdesign_comparison_specialist_20261123 | specialist | partial | chat: task3_subagent | [run](../../../../runs/task_003_pd1_framework_guided_cdr_design/run_010_diffab_igdesign_comparison_specialist_20261123/run.json) · [config](../../../../config/tasks/task_003_pd1_framework_guided_cdr_design/run_010_diffab_igdesign_comparison_specialist_20261123.json) · [results](../../../../results/task_003_pd1_framework_guided_cdr_design/run_010_diffab_igdesign_comparison_specialist_20261123/REPORT.md) |

Reference columns distinguish published literature values from executed native/parent controls. Leaders apply to the stated metric, predictor, construct and sample scope. Score changes are computational results.

## Workflow outcomes

### run_005_specialist_20261130

[Scientific report](../../../../results/task_003_pd1_framework_guided_cdr_design/run_005_specialist_20261130/scientific_report.md).

Saved shortlist, first five rows (original selection order).

| rank | candidate_id | workflow | protenix_best_iptm | protenix_best_plddt | cdr_h3l3_plddt | epitope_overlap_fraction | contacts_ca_lt6_pairs | paratope_n | n_liability_flags |
|---|---|---|---|---|---|---|---|---|---|
| 1 | W2_006 | W2_igdesign | 0.8221 | 90.74 | 86.26 | 0.1923 | 7 | 55 | 0 |
| 2 | W2_001 | W2_igdesign | 0.8091 | 90.38 | 85.68 | 0.1538 | 7 | 58 | 0 |
| 3 | w3_diffab_025 | W3_diffab | 0.8073 | 92.22 | 94.96 | 0.1154 | 10 | 37 | 1 |
| 4 | W2_021 | W2_igdesign | 0.7997 | 90.2 | 85.08 | 0.1538 | 7 | 57 | 0 |
| 5 | W2_015 | W2_igdesign | 0.798 | 90.17 | 84.39 | 0.1923 | 7 | 56 | 0 |

[Complete shortlist](../../../../results/task_003_pd1_framework_guided_cdr_design/run_005_specialist_20261130/shortlist.csv).

## Highlighted endpoint

![Specialist computational results](figures/specialist_results.png)

## Complete benchmark tables

Each table preserves its original columns, units, sampling labels and comparison scope. Named revisions are retained as revisions, not additional experiments. Chat-observed tables document saved evidence and do not independently establish who generated it.

<details>
<summary>Table 1: scientific table — 454 rows</summary>


Records: `run_005_specialist_20261130`, `run_010_diffab_igdesign_comparison_specialist_20261123`.


[benchmark_comparison.csv](../../../../results/task_003_pd1_framework_guided_cdr_design/run_005_specialist_20261130/benchmark_comparison.csv). Byte-identical copies are displayed once.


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
