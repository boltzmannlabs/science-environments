# Task 14: Antibody specialist vs reference — fxi igdesign cdr redesign

Task **14** · 2 Agent Scientist and 1 specialist scientific records · 3 linked chat records. Repeated tables and chat views retain their identities and are not counted as independent experiments.

[Published reference and metric definitions](../../../definitions/task_014_fxi_igdesign_cdr_redesign/reference.md).

[Agent Scientist vs reference](agent_scientist_vs_reference.md) · [Antibody specialist vs reference](specialist_vs_reference.md) · [Agent Scientist vs antibody specialist](agent_scientist_vs_specialist.md)

## Best verified specialist results

**altA_hcdr3_r080**: ABB2 Fv scRMSD **0.527208** versus matched control 0.562666 angstrom — **6.30% favorable score change**. ABB2, 6HHC, same framework alignment; existing-pool candidate reselection.

The highlighted result is metric-specific. The complete tables below include every available specialist workflow and saved revision; distinct protocols have separate leaders.

| Candidate | Metric | Matched reference | Specialist result | Candidate − reference | Favorable change |
|---|---|---|---|---|---|
| altA_hcdr3_r080 | ABB2 Fv scRMSD (angstrom) | 0.562666 | 0.527208 | -0.0354577 | 6.30% |

## Runs included

| Run / evidence record | Mode | Recorded status | Evidence type | Files |
|---|---|---|---|---|
| run_003_specialist_20261130 | specialist | completed | scientific record | [run](../../../../runs/task_014_fxi_igdesign_cdr_redesign/run_003_specialist_20261130/run.json) · [config](../../../../config/tasks/task_014_fxi_igdesign_cdr_redesign/run_003_specialist_20261130.json) · [results](../../../../results/task_014_fxi_igdesign_cdr_redesign/run_003_specialist_20261130/REPORT.md) |
| run_006_igdesign_abb2_abb3_specialist_20261128 | specialist | partial | chat: task14_subagent | [run](../../../../runs/task_014_fxi_igdesign_cdr_redesign/run_006_igdesign_abb2_abb3_specialist_20261128/run.json) · [config](../../../../config/tasks/task_014_fxi_igdesign_cdr_redesign/run_006_igdesign_abb2_abb3_specialist_20261128.json) · [results](../../../../results/task_014_fxi_igdesign_cdr_redesign/run_006_igdesign_abb2_abb3_specialist_20261128/REPORT.md) |

Reference columns distinguish published literature values from executed native/parent controls. Leaders apply to the stated metric, predictor, construct and sample scope. Score changes are computational results.

## Workflow outcomes

### run_003_specialist_20261130

[Scientific report](../../../../results/task_014_fxi_igdesign_cdr_redesign/run_003_specialist_20261130/scientific_report.md).

Saved shortlist, first five rows (original selection order).

| rank | candidate_id | entry_role | arm | abb2_fv_A | abb2_hcdr3_A | abb3_fv_A | abb3_hcdr3_A | abb2_beats_native | abb3_beats_native |
|---|---|---|---|---|---|---|---|---|---|
| 1 | altA_hcdr3_r080 | candidate | ALT_A_RESELECT | 0.5272084178024968 | 1.5182091518548086 | 0.9464389309791362 | 2.178521797123616 | True | False |
| 2 | altA_hcdr3_r022 | candidate | ALT_A_RESELECT | 0.554649086580171 | 1.7331251524257534 | 0.8860903043627396 | 2.234443047047882 | True | False |
| 3 | altB_hcdr3_r000 | candidate | ALT_B_PARENTAWARE | 0.6157093810605077 | 2.0134951550290245 | 1.0615862226691029 | 2.4152914888266284 | False | False |
| 4 | altA_hcdr123_r070 | candidate | ALT_A_RESELECT | 0.6186048135679758 | 1.8998098988694834 | 1.0909977385955816 | 2.5968135138656394 | False | False |
| 5 | altA_hcdr3_r012 | candidate | ALT_A_RESELECT | 0.6268795579017757 | 1.9358493488058885 | 1.0728370115506511 | 2.5456270814013693 | False | False |

[Complete shortlist](../../../../results/task_014_fxi_igdesign_cdr_redesign/run_003_specialist_20261130/shortlist.csv).

## Highlighted endpoint

![Specialist computational results](figures/specialist_results.png)

## Complete benchmark tables

Each table preserves its original columns, units, sampling labels and comparison scope. Named revisions are retained as revisions, not additional experiments. Chat-observed tables document saved evidence and do not independently establish who generated it.

<details>
<summary>Table 1: scientific table — 230 rows</summary>


Records: `run_003_specialist_20261130`.


[benchmark_comparison.csv](../../../../results/task_014_fxi_igdesign_cdr_redesign/run_003_specialist_20261130/benchmark_comparison.csv). Byte-identical copies are displayed once.


| endpoint | scope | value_class | candidate_id | this_run_value | unit | published_reference_value | comparator_label | comparator_note |
|---|---|---|---|---|---|---|---|---|
| scRMSD_vs_experimental_6HHC | hcdr1 | executed_computed | ABB3-local:phase_native | 0.5549674980908275 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr2 | executed_computed | ABB3-local:phase_native | 0.9752814132049659 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr3 | executed_computed | ABB3-local:phase_native | 2.1682312161212143 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr123 | executed_computed | ABB3-local:phase_native | 1.5667806654625887 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | fv | executed_computed | ABB3-local:phase_native | 0.8405489281921306 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr1 | executed_computed | ABB3-local:altA_hcdr3_r012 | 0.798644451128001 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr2 | executed_computed | ABB3-local:altA_hcdr3_r012 | 1.740148027836399 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr3 | executed_computed | ABB3-local:altA_hcdr3_r012 | 2.5456270814013693 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr123 | executed_computed | ABB3-local:altA_hcdr3_r012 | 1.9789444158799996 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | fv | executed_computed | ABB3-local:altA_hcdr3_r012 | 1.0728370115506511 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr1 | executed_computed | ABB3-local:altA_hcdr3_r082 | 0.7253633108288055 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr2 | executed_computed | ABB3-local:altA_hcdr3_r082 | 1.683492325287696 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr3 | executed_computed | ABB3-local:altA_hcdr3_r082 | 2.414167822858179 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr123 | executed_computed | ABB3-local:altA_hcdr3_r082 | 1.8813885951788483 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | fv | executed_computed | ABB3-local:altA_hcdr3_r082 | 1.0452473261352841 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr1 | executed_computed | ABB3-local:altA_hcdr3_r022 | 0.6246530008626554 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr2 | executed_computed | ABB3-local:altA_hcdr3_r022 | 1.2392724240885367 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr3 | executed_computed | ABB3-local:altA_hcdr3_r022 | 2.234443047047882 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr123 | executed_computed | ABB3-local:altA_hcdr3_r022 | 1.664160393020561 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | fv | executed_computed | ABB3-local:altA_hcdr3_r022 | 0.8860903043627396 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr1 | executed_computed | ABB3-local:altA_hcdr3_r027 | 0.7106394410547411 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr2 | executed_computed | ABB3-local:altA_hcdr3_r027 | 1.5990427817705284 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr3 | executed_computed | ABB3-local:altA_hcdr3_r027 | 2.8147421196176214 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr123 | executed_computed | ABB3-local:altA_hcdr3_r027 | 2.096726689178287 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | fv | executed_computed | ABB3-local:altA_hcdr3_r027 | 1.0601759582363792 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr1 | executed_computed | ABB3-local:altA_hcdr3_r065 | 0.854623732795216 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr2 | executed_computed | ABB3-local:altA_hcdr3_r065 | 1.5240716113177677 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr3 | executed_computed | ABB3-local:altA_hcdr3_r065 | 1.5250855783060615 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr123 | executed_computed | ABB3-local:altA_hcdr3_r065 | 1.3729144218714417 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | fv | executed_computed | ABB3-local:altA_hcdr3_r065 | 0.8643278092175416 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr1 | executed_computed | ABB3-local:altA_hcdr3_r080 | 0.629446459356133 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr2 | executed_computed | ABB3-local:altA_hcdr3_r080 | 1.4511465090388032 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr3 | executed_computed | ABB3-local:altA_hcdr3_r080 | 2.178521797123616 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr123 | executed_computed | ABB3-local:altA_hcdr3_r080 | 1.678604471230205 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | fv | executed_computed | ABB3-local:altA_hcdr3_r080 | 0.9464389309791362 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr1 | executed_computed | ABB3-local:altA_hcdr123_r070 | 0.7623327347095122 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr2 | executed_computed | ABB3-local:altA_hcdr123_r070 | 1.7447741912719872 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr3 | executed_computed | ABB3-local:altA_hcdr123_r070 | 2.5968135138656394 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr123 | executed_computed | ABB3-local:altA_hcdr123_r070 | 2.005748900903959 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | fv | executed_computed | ABB3-local:altA_hcdr123_r070 | 1.0909977385955816 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr1 | executed_computed | ABB3-local:altA_hcdr123_r035 | 0.694924540492987 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr2 | executed_computed | ABB3-local:altA_hcdr123_r035 | 1.7365859341584893 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr3 | executed_computed | ABB3-local:altA_hcdr123_r035 | 2.8345518001984984 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr123 | executed_computed | ABB3-local:altA_hcdr123_r035 | 2.137030629197206 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | fv | executed_computed | ABB3-local:altA_hcdr123_r035 | 1.108109873376258 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr1 | executed_computed | ABB3-local:altA_hcdr123_r082 | 0.7797469721891493 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr2 | executed_computed | ABB3-local:altA_hcdr123_r082 | 1.9386624235325582 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr3 | executed_computed | ABB3-local:altA_hcdr123_r082 | 2.524838413040393 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr123 | executed_computed | ABB3-local:altA_hcdr123_r082 | 2.0154904923682584 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | fv | executed_computed | ABB3-local:altA_hcdr123_r082 | 1.1252228007461367 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr1 | executed_computed | ABB3-local:altA_hcdr123_r034 | 0.6303329499854475 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr2 | executed_computed | ABB3-local:altA_hcdr123_r034 | 1.3180416503125063 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr3 | executed_computed | ABB3-local:altA_hcdr123_r034 | 2.3534787195223146 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr123 | executed_computed | ABB3-local:altA_hcdr123_r034 | 1.7526495650727774 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | fv | executed_computed | ABB3-local:altA_hcdr123_r034 | 0.9451764139060781 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr1 | executed_computed | ABB3-local:altA_hcdr123_r067 | 0.7632936383661714 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr2 | executed_computed | ABB3-local:altA_hcdr123_r067 | 1.6250688326317395 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr3 | executed_computed | ABB3-local:altA_hcdr123_r067 | 2.722607632737942 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr123 | executed_computed | ABB3-local:altA_hcdr123_r067 | 2.0523445574911983 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | fv | executed_computed | ABB3-local:altA_hcdr123_r067 | 1.073958888470876 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr1 | executed_computed | ABB3-local:altA_hcdr123_r016 | 0.8265801110296276 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr2 | executed_computed | ABB3-local:altA_hcdr123_r016 | 1.4361838605489112 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr3 | executed_computed | ABB3-local:altA_hcdr123_r016 | 1.7547745907330172 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr123 | executed_computed | ABB3-local:altA_hcdr123_r016 | 1.4621301221125431 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | fv | executed_computed | ABB3-local:altA_hcdr123_r016 | 0.8844457476262126 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr1 | executed_computed | ABB3-local:altB_hcdr3_r004 | 0.704090271027548 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr2 | executed_computed | ABB3-local:altB_hcdr3_r004 | 1.3071239942519692 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr3 | executed_computed | ABB3-local:altB_hcdr3_r004 | 2.2946611158404044 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr123 | executed_computed | ABB3-local:altB_hcdr3_r004 | 1.722924891232109 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | fv | executed_computed | ABB3-local:altB_hcdr3_r004 | 0.8994385640477393 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr1 | executed_computed | ABB3-local:altB_hcdr3_r005 | 0.5485640732385672 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr2 | executed_computed | ABB3-local:altB_hcdr3_r005 | 1.0830446178544204 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr3 | executed_computed | ABB3-local:altB_hcdr3_r005 | 2.97790694757239 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr123 | executed_computed | ABB3-local:altB_hcdr3_r005 | 2.093292677222533 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | fv | executed_computed | ABB3-local:altB_hcdr3_r005 | 0.9886532059563847 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr1 | executed_computed | ABB3-local:altB_hcdr3_r011 | 0.8684032692927456 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr2 | executed_computed | ABB3-local:altB_hcdr3_r011 | 1.9495883899312239 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr3 | executed_computed | ABB3-local:altB_hcdr3_r011 | 1.8679771902579316 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr123 | executed_computed | ABB3-local:altB_hcdr3_r011 | 1.6795068776423892 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | fv | executed_computed | ABB3-local:altB_hcdr3_r011 | 1.0246970225336245 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr1 | executed_computed | ABB3-local:altB_hcdr3_r000 | 0.7721852201626362 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr2 | executed_computed | ABB3-local:altB_hcdr3_r000 | 1.7433920820918765 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr3 | executed_computed | ABB3-local:altB_hcdr3_r000 | 2.4152914888266284 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr123 | executed_computed | ABB3-local:altB_hcdr3_r000 | 1.9021105919576295 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | fv | executed_computed | ABB3-local:altB_hcdr3_r000 | 1.0615862226691029 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr1 | executed_computed | ABB3-local:altB_hcdr3_r003 | 0.7822059711221075 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr2 | executed_computed | ABB3-local:altB_hcdr3_r003 | 1.7280652605299682 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr3 | executed_computed | ABB3-local:altB_hcdr3_r003 | 2.8318705772636563 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr123 | executed_computed | ABB3-local:altB_hcdr3_r003 | 2.141847642365617 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | fv | executed_computed | ABB3-local:altB_hcdr3_r003 | 1.070642089600337 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr1 | executed_computed | ABB3-local:altB_hcdr3_r009 | 0.7822059711221075 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr2 | executed_computed | ABB3-local:altB_hcdr3_r009 | 1.7280652605299682 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr3 | executed_computed | ABB3-local:altB_hcdr3_r009 | 2.8318705772636563 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr123 | executed_computed | ABB3-local:altB_hcdr3_r009 | 2.141847642365617 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | fv | executed_computed | ABB3-local:altB_hcdr3_r009 | 1.070642089600337 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr1 | executed_computed | ABB3-local:altB_hcdr3_r010 | 0.6212590959232892 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr2 | executed_computed | ABB3-local:altB_hcdr3_r010 | 1.5141765784872492 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr3 | executed_computed | ABB3-local:altB_hcdr3_r010 | 2.1507452709940633 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr123 | executed_computed | ABB3-local:altB_hcdr3_r010 | 1.6770634893292773 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | fv | executed_computed | ABB3-local:altB_hcdr3_r010 | 0.9633645894630012 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr1 | executed_computed | ABB3-local:altB_hcdr3_r001 | 0.9371887447388636 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr2 | executed_computed | ABB3-local:altB_hcdr3_r001 | 1.9520850125425098 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr3 | executed_computed | ABB3-local:altB_hcdr3_r001 | 1.9537250532640722 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr123 | executed_computed | ABB3-local:altB_hcdr3_r001 | 1.7333763117350156 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | fv | executed_computed | ABB3-local:altB_hcdr3_r001 | 1.0133277407950683 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr1 | executed_computed | ABB2-rank0:phase_native | 0.3540852247135667 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr2 | executed_computed | ABB2-rank0:phase_native | 0.40602107183522834 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr3 | executed_computed | ABB2-rank0:phase_native | 1.902801202849487 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr123 | executed_computed | ABB2-rank0:phase_native | 1.3050342456258193 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | fv | executed_computed | ABB2-rank0:phase_native | 0.5626661011471331 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr1 | executed_computed | ABB2-rank0:altA_hcdr3_r012 | 0.5673498446187977 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr2 | executed_computed | ABB2-rank0:altA_hcdr3_r012 | 0.7175208161140257 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr3 | executed_computed | ABB2-rank0:altA_hcdr3_r012 | 1.9358493488058885 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr123 | executed_computed | ABB2-rank0:altA_hcdr3_r012 | 1.3822949540342218 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | fv | executed_computed | ABB2-rank0:altA_hcdr3_r012 | 0.6268795579017757 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr1 | executed_computed | ABB2-rank0:altA_hcdr3_r082 | 0.356795883549644 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr2 | executed_computed | ABB2-rank0:altA_hcdr3_r082 | 0.7284951194092647 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr3 | executed_computed | ABB2-rank0:altA_hcdr3_r082 | 2.5790079084542175 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr123 | executed_computed | ABB2-rank0:altA_hcdr3_r082 | 1.7785186670902982 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | fv | executed_computed | ABB2-rank0:altA_hcdr3_r082 | 0.7392786404624974 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr1 | executed_computed | ABB2-rank0:altA_hcdr3_r022 | 0.3664705524912319 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr2 | executed_computed | ABB2-rank0:altA_hcdr3_r022 | 0.5185127882211604 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr3 | executed_computed | ABB2-rank0:altA_hcdr3_r022 | 1.7331251524257534 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr123 | executed_computed | ABB2-rank0:altA_hcdr3_r022 | 1.2073574127386946 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | fv | executed_computed | ABB2-rank0:altA_hcdr3_r022 | 0.554649086580171 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr1 | executed_computed | ABB2-rank0:altA_hcdr3_r027 | 0.5292555393454018 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr2 | executed_computed | ABB2-rank0:altA_hcdr3_r027 | 0.6815471828093291 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr3 | executed_computed | ABB2-rank0:altA_hcdr3_r027 | 2.5758705689046297 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr123 | executed_computed | ABB2-rank0:altA_hcdr3_r027 | 1.7831912824786025 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | fv | executed_computed | ABB2-rank0:altA_hcdr3_r027 | 0.7408620889146249 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr1 | executed_computed | ABB2-rank0:altA_hcdr3_r065 | 0.5094402050986833 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr2 | executed_computed | ABB2-rank0:altA_hcdr3_r065 | 0.5745062501538517 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr3 | executed_computed | ABB2-rank0:altA_hcdr3_r065 | 2.839797402468114 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr123 | executed_computed | ABB2-rank0:altA_hcdr3_r065 | 1.9436415765448167 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | fv | executed_computed | ABB2-rank0:altA_hcdr3_r065 | 0.7875596644567896 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr1 | executed_computed | ABB2-rank0:altA_hcdr3_r080 | 0.49493935168633657 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr2 | executed_computed | ABB2-rank0:altA_hcdr3_r080 | 0.5504317908688557 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr3 | executed_computed | ABB2-rank0:altA_hcdr3_r080 | 1.5182091518548086 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr123 | executed_computed | ABB2-rank0:altA_hcdr3_r080 | 1.0883075807632876 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | fv | executed_computed | ABB2-rank0:altA_hcdr3_r080 | 0.5272084178024968 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr1 | executed_computed | ABB2-rank0:altA_hcdr123_r070 | 0.4236538473651772 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr2 | executed_computed | ABB2-rank0:altA_hcdr123_r070 | 0.7415422016787039 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr3 | executed_computed | ABB2-rank0:altA_hcdr123_r070 | 1.8998098988694834 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr123 | executed_computed | ABB2-rank0:altA_hcdr123_r070 | 1.3487612302177279 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | fv | executed_computed | ABB2-rank0:altA_hcdr123_r070 | 0.6186048135679758 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr1 | executed_computed | ABB2-rank0:altA_hcdr123_r035 | 0.4137488609544969 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr2 | executed_computed | ABB2-rank0:altA_hcdr123_r035 | 0.8755095415250096 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr3 | executed_computed | ABB2-rank0:altA_hcdr123_r035 | 2.2311674985571823 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr123 | executed_computed | ABB2-rank0:altA_hcdr123_r035 | 1.5780504111519977 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | fv | executed_computed | ABB2-rank0:altA_hcdr123_r035 | 0.6754743206792203 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr1 | executed_computed | ABB2-rank0:altA_hcdr123_r082 | 0.3283597100243059 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr2 | executed_computed | ABB2-rank0:altA_hcdr123_r082 | 0.8271387673734824 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr3 | executed_computed | ABB2-rank0:altA_hcdr123_r082 | 2.641454061065873 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr123 | executed_computed | ABB2-rank0:altA_hcdr123_r082 | 1.8292683986496847 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | fv | executed_computed | ABB2-rank0:altA_hcdr123_r082 | 0.7496087270508632 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr1 | executed_computed | ABB2-rank0:altA_hcdr123_r034 | 0.44004644495102124 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr2 | executed_computed | ABB2-rank0:altA_hcdr123_r034 | 0.7255983167436367 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr3 | executed_computed | ABB2-rank0:altA_hcdr123_r034 | 2.1036013593639087 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr123 | executed_computed | ABB2-rank0:altA_hcdr123_r034 | 1.477274671029938 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | fv | executed_computed | ABB2-rank0:altA_hcdr123_r034 | 0.6575997413253133 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr1 | executed_computed | ABB2-rank0:altA_hcdr123_r067 | 0.4430910255638424 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr2 | executed_computed | ABB2-rank0:altA_hcdr123_r067 | 0.5511254143213952 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr3 | executed_computed | ABB2-rank0:altA_hcdr123_r067 | 2.714847601698826 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr123 | executed_computed | ABB2-rank0:altA_hcdr123_r067 | 1.8552415823712074 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | fv | executed_computed | ABB2-rank0:altA_hcdr123_r067 | 0.7611729714432585 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr1 | executed_computed | ABB2-rank0:altA_hcdr123_r016 | 0.436447602356589 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr2 | executed_computed | ABB2-rank0:altA_hcdr123_r016 | 0.6226445031619037 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr3 | executed_computed | ABB2-rank0:altA_hcdr123_r016 | 2.823583443598352 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr123 | executed_computed | ABB2-rank0:altA_hcdr123_r016 | 1.9322087282289493 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | fv | executed_computed | ABB2-rank0:altA_hcdr123_r016 | 0.7837580893221893 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr1 | executed_computed | ABB2-rank0:altB_hcdr3_r004 | 0.5049042541975335 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr2 | executed_computed | ABB2-rank0:altB_hcdr3_r004 | 0.7591782406279732 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr3 | executed_computed | ABB2-rank0:altB_hcdr3_r004 | 2.862379623486222 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr123 | executed_computed | ABB2-rank0:altB_hcdr3_r004 | 1.9753835216618034 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | fv | executed_computed | ABB2-rank0:altB_hcdr3_r004 | 0.8007009251094711 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr1 | executed_computed | ABB2-rank0:altB_hcdr3_r005 | 0.32215019940083583 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr2 | executed_computed | ABB2-rank0:altB_hcdr3_r005 | 0.664567173074857 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr3 | executed_computed | ABB2-rank0:altB_hcdr3_r005 | 2.3671563297573366 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr123 | executed_computed | ABB2-rank0:altB_hcdr3_r005 | 1.631669553171447 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | fv | executed_computed | ABB2-rank0:altB_hcdr3_r005 | 0.6892914069312732 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr1 | executed_computed | ABB2-rank0:altB_hcdr3_r011 | 0.5258834719813203 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr2 | executed_computed | ABB2-rank0:altB_hcdr3_r011 | 0.5405093467276221 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr3 | executed_computed | ABB2-rank0:altB_hcdr3_r011 | 2.694103326587347 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr123 | executed_computed | ABB2-rank0:altB_hcdr3_r011 | 1.8467691806027602 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | fv | executed_computed | ABB2-rank0:altB_hcdr3_r011 | 0.7574648519393761 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr1 | executed_computed | ABB2-rank0:altB_hcdr3_r000 | 0.36744062756125884 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr2 | executed_computed | ABB2-rank0:altB_hcdr3_r000 | 0.656851696060753 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr3 | executed_computed | ABB2-rank0:altB_hcdr3_r000 | 2.0134951550290245 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr123 | executed_computed | ABB2-rank0:altB_hcdr3_r000 | 1.4048665384450363 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | fv | executed_computed | ABB2-rank0:altB_hcdr3_r000 | 0.6157093810605077 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr1 | executed_computed | ABB2-rank0:altB_hcdr3_r003 | 0.5089950647448792 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr2 | executed_computed | ABB2-rank0:altB_hcdr3_r003 | 0.68093973528982 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr3 | executed_computed | ABB2-rank0:altB_hcdr3_r003 | 2.6408458729930566 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr123 | executed_computed | ABB2-rank0:altB_hcdr3_r003 | 1.8236464911517034 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | fv | executed_computed | ABB2-rank0:altB_hcdr3_r003 | 0.7520113321112922 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr1 | executed_computed | ABB2-rank0:altB_hcdr3_r009 | 0.5089950647448792 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr2 | executed_computed | ABB2-rank0:altB_hcdr3_r009 | 0.68093973528982 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr3 | executed_computed | ABB2-rank0:altB_hcdr3_r009 | 2.6408458729930566 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr123 | executed_computed | ABB2-rank0:altB_hcdr3_r009 | 1.8236464911517034 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | fv | executed_computed | ABB2-rank0:altB_hcdr3_r009 | 0.7520113321112922 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr1 | executed_computed | ABB2-rank0:altB_hcdr3_r010 | 0.551853826107306 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr2 | executed_computed | ABB2-rank0:altB_hcdr3_r010 | 0.5134342330064064 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr3 | executed_computed | ABB2-rank0:altB_hcdr3_r010 | 3.01544343238344 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr123 | executed_computed | ABB2-rank0:altB_hcdr3_r010 | 2.0573916117330393 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | fv | executed_computed | ABB2-rank0:altB_hcdr3_r010 | 0.8223236144993226 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr1 | executed_computed | ABB2-rank0:altB_hcdr3_r001 | 0.5108426546301175 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr2 | executed_computed | ABB2-rank0:altB_hcdr3_r001 | 0.5302007240775571 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr3 | executed_computed | ABB2-rank0:altB_hcdr3_r001 | 2.702801945667447 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | hcdr123 | executed_computed | ABB2-rank0:altB_hcdr3_r001 | 1.8504741503506599 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | fv | executed_computed | ABB2-rank0:altB_hcdr3_r001 | 0.7575939407206902 | angstrom |  | matched | same experimental 6HHC, 198-CA fit; predictors separate |
| scRMSD_vs_experimental_6HHC | fv | prior_rescored_computed | PRIOR_ABB3:t014sub_ab_hcdr123_s01 | 0.8261768757631229 | angstrom |  | matched | prior genuine structures rescored on new experimental protocol; reuse only |
| scRMSD_vs_experimental_6HHC | fv | prior_rescored_computed | PRIOR_ABB3:t014sub_ab_hcdr123_s02 | 0.9138869478932339 | angstrom |  | matched | prior genuine structures rescored on new experimental protocol; reuse only |
| scRMSD_vs_experimental_6HHC | fv | prior_rescored_computed | PRIOR_ABB3:t014sub_ab_hcdr123_s03 | 0.8281502814444968 | angstrom |  | matched | prior genuine structures rescored on new experimental protocol; reuse only |
| scRMSD_vs_experimental_6HHC | fv | prior_rescored_computed | PRIOR_ABB3:t014sub_ab_hcdr3_s02 | 0.9125730938944866 | angstrom |  | matched | prior genuine structures rescored on new experimental protocol; reuse only |
| scRMSD_vs_experimental_6HHC | fv | prior_rescored_computed | PRIOR_ABB3:t014sub_ab_hcdr3_s11 | 1.025169378597515 | angstrom |  | matched | prior genuine structures rescored on new experimental protocol; reuse only |
| scRMSD_vs_experimental_6HHC | fv | prior_rescored_computed | PRIOR_ABB3:t014sub_ab_hcdr3_s15 | 0.9220689766568279 | angstrom |  | matched | prior genuine structures rescored on new experimental protocol; reuse only |
| scRMSD_vs_experimental_6HHC | fv | prior_rescored_computed | PRIOR_ABB3:t014sub_ig_hcdr123_1shot_s000 | 1.10372731360115 | angstrom |  | matched | prior genuine structures rescored on new experimental protocol; reuse only |
| scRMSD_vs_experimental_6HHC | fv | prior_rescored_computed | PRIOR_ABB3:t014sub_ig_hcdr123_best100_s023 | 1.0055909597955208 | angstrom |  | matched | prior genuine structures rescored on new experimental protocol; reuse only |
| scRMSD_vs_experimental_6HHC | fv | prior_rescored_computed | PRIOR_ABB3:t014sub_ig_hcdr123_best100_s090 | 1.074817053691102 | angstrom |  | matched | prior genuine structures rescored on new experimental protocol; reuse only |
| scRMSD_vs_experimental_6HHC | fv | prior_rescored_computed | PRIOR_ABB3:t014sub_ig_hcdr123_best100_s092 | 0.8634742930394497 | angstrom |  | matched | prior genuine structures rescored on new experimental protocol; reuse only |
| scRMSD_vs_experimental_6HHC | fv | prior_rescored_computed | PRIOR_ABB3:t014sub_ig_hcdr3_1shot_s000 | 1.0718945776917899 | angstrom |  | matched | prior genuine structures rescored on new experimental protocol; reuse only |
| scRMSD_vs_experimental_6HHC | fv | prior_rescored_computed | PRIOR_ABB3:t014sub_ig_hcdr3_best100_s022 | 0.8860903043627396 | angstrom |  | matched | prior genuine structures rescored on new experimental protocol; reuse only |
| scRMSD_vs_experimental_6HHC | fv | prior_rescored_computed | PRIOR_ABB3:t014sub_ig_hcdr3_best100_s035 | 1.0902872398093881 | angstrom |  | matched | prior genuine structures rescored on new experimental protocol; reuse only |
| scRMSD_vs_experimental_6HHC | fv | prior_rescored_computed | PRIOR_ABB3:t014sub_ig_hcdr3_best100_s084 | 0.9098017331471345 | angstrom |  | matched | prior genuine structures rescored on new experimental protocol; reuse only |
| scRMSD_vs_experimental_6HHC | fv | prior_rescored_computed | PRIOR_ABB3:t014sub_reference | 0.8405489281921306 | angstrom |  | matched | prior genuine structures rescored on new experimental protocol; reuse only |
| scRMSD | hcdr1 | source_reported | published ABB2 control |  | angstrom | 0.3017 | non_comparable | context only |
| scRMSD | hcdr2 | source_reported | published ABB2 control |  | angstrom | 0.4394 | non_comparable | context only |
| scRMSD | hcdr3 | source_reported | published ABB2 control |  | angstrom | 1.9335 | non_comparable | context only |
| scRMSD | hcdr123 | source_reported | published ABB2 control |  | angstrom | 1.3245 | non_comparable | context only |
| scRMSD | fv | source_reported | published ABB2 control |  | angstrom | 0.5759 | non_comparable | context only |


</details>

<details>
<summary>Table 2: chat-observed table — 88 rows</summary>


Records: `run_006_igdesign_abb2_abb3_specialist_20261128`.


[benchmark_comparison.csv](../../../../results/task_014_fxi_igdesign_cdr_redesign/run_006_igdesign_abb2_abb3_specialist_20261128/artifacts/run_001_subagent_20261128t051639z/fxi_results/benchmark_comparison.csv). Byte-identical copies are displayed once.


| endpoint | scope | value_class | sampling_rule | n_samples | seed | candidate_id | this_run_value | unit | published_reference_value | published_reference_predictor | published_scope | comparator_label | comparator_note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| native_recovery_AAR | HCDR3 | source_reported | published aggregate |  |  | aggregate |  | fraction 0-1 | not published per-case in reference.md | IgDesign preprint | aggregate | unavailable | Reference defines metric; no per-case AAR published |
| native_recovery_AAR | hcdr3 | executed_computed | 1-shot | 1 | 0 | hcdr3_1shot | 0.6923076923076923 | fraction 0-1 |  |  |  | matched | executed IgDesign reconstruction, native key in evaluator |
| native_recovery_AAR | hcdr3 | executed_computed | best-of-100 | 100 | 1 | hcdr3_best100 | 0.8461538461538461 | fraction 0-1 |  |  |  | matched | executed IgDesign reconstruction, native key in evaluator |
| native_recovery_AAR | hcdr123 | executed_computed | 1-shot | 1 | 0 | hcdr123_1shot | 0.7241379310344828 | fraction 0-1 |  |  |  | matched | executed IgDesign reconstruction, native key in evaluator |
| native_recovery_AAR | hcdr123 | executed_computed | best-of-100 | 100 | 1 | hcdr123_best100 | 0.7931034482758621 | fraction 0-1 |  |  |  | matched | executed IgDesign reconstruction, native key in evaluator |
| native_recovery_AAR | hcdr3 | executed_computed | best-of-20 | 20 | not exposed | antibmpnn_hcdr3 | 0.6923076923076923 | fraction 0-1 |  |  |  | matched | hosted AntiBMPNN; different sampling budget than 100 |
| native_recovery_AAR | hcdr123 | executed_computed | best-of-20 | 20 | not exposed | antibmpnn_hcdr123 | 0.7241379310344828 | fraction 0-1 |  |  |  | matched | hosted AntiBMPNN; different sampling budget than 100 |
| scRMSD | HCDR1 | source_reported | published positive control |  |  | reference |  | angstrom | 0.3017 | ABB2 | unmodified Osocimab | non_comparable | predictor/ensemble/reference/fit differ; context only |
| scRMSD | HCDR2 | source_reported | published positive control |  |  | reference |  | angstrom | 0.4394 | ABB2 | unmodified Osocimab | non_comparable | predictor/ensemble/reference/fit differ; context only |
| scRMSD | HCDR3 | source_reported | published positive control |  |  | reference |  | angstrom | 1.9335 | ABB2 | unmodified Osocimab | non_comparable | predictor/ensemble/reference/fit differ; context only |
| scRMSD | HCDR123 | source_reported | published positive control |  |  | reference |  | angstrom | 1.3245 | ABB2 | unmodified Osocimab | non_comparable | predictor/ensemble/reference/fit differ; context only |
| scRMSD | Fv | source_reported | published positive control |  |  | reference |  | angstrom | 0.5759 | ABB2 | unmodified Osocimab | non_comparable | predictor/ensemble/reference/fit differ; context only |
| scRMSD | hcdr1 | executed_computed | single-model ABB3-local | 1 | deterministic | t014sub_reference | 0.0 | angstrom |  |  |  | matched | ABB3-local vs ABB3-predicted native; 198-CA framework fit; not Boltz2/paper-equivalent |
| scRMSD | hcdr2 | executed_computed | single-model ABB3-local | 1 | deterministic | t014sub_reference | 0.0 | angstrom |  |  |  | matched | ABB3-local vs ABB3-predicted native; 198-CA framework fit; not Boltz2/paper-equivalent |
| scRMSD | hcdr3 | executed_computed | single-model ABB3-local | 1 | deterministic | t014sub_reference | 0.0 | angstrom |  |  |  | matched | ABB3-local vs ABB3-predicted native; 198-CA framework fit; not Boltz2/paper-equivalent |
| scRMSD | hcdr123 | executed_computed | single-model ABB3-local | 1 | deterministic | t014sub_reference | 0.0 | angstrom |  |  |  | matched | ABB3-local vs ABB3-predicted native; 198-CA framework fit; not Boltz2/paper-equivalent |
| scRMSD | fv | executed_computed | single-model ABB3-local | 1 | deterministic | t014sub_reference | 0.0 | angstrom |  |  |  | matched | ABB3-local vs ABB3-predicted native; 198-CA framework fit; not Boltz2/paper-equivalent |
| scRMSD | hcdr1 | executed_computed | single-model ABB3-local | 1 | deterministic | t014sub_ig_hcdr3_1shot_s000 | 0.5576 | angstrom |  |  |  | matched | ABB3-local vs ABB3-predicted native; 198-CA framework fit; not Boltz2/paper-equivalent |
| scRMSD | hcdr2 | executed_computed | single-model ABB3-local | 1 | deterministic | t014sub_ig_hcdr3_1shot_s000 | 0.9373 | angstrom |  |  |  | matched | ABB3-local vs ABB3-predicted native; 198-CA framework fit; not Boltz2/paper-equivalent |
| scRMSD | hcdr3 | executed_computed | single-model ABB3-local | 1 | deterministic | t014sub_ig_hcdr3_1shot_s000 | 1.7345 | angstrom |  |  |  | matched | ABB3-local vs ABB3-predicted native; 198-CA framework fit; not Boltz2/paper-equivalent |
| scRMSD | hcdr123 | executed_computed | single-model ABB3-local | 1 | deterministic | t014sub_ig_hcdr3_1shot_s000 | 1.2949 | angstrom |  |  |  | matched | ABB3-local vs ABB3-predicted native; 198-CA framework fit; not Boltz2/paper-equivalent |
| scRMSD | fv | executed_computed | single-model ABB3-local | 1 | deterministic | t014sub_ig_hcdr3_1shot_s000 | 0.638 | angstrom |  |  |  | matched | ABB3-local vs ABB3-predicted native; 198-CA framework fit; not Boltz2/paper-equivalent |
| scRMSD | hcdr1 | executed_computed | single-model ABB3-local | 1 | deterministic | t014sub_ig_hcdr3_best100_s022 | 0.2527 | angstrom |  |  |  | matched | ABB3-local vs ABB3-predicted native; 198-CA framework fit; not Boltz2/paper-equivalent |
| scRMSD | hcdr2 | executed_computed | single-model ABB3-local | 1 | deterministic | t014sub_ig_hcdr3_best100_s022 | 0.411 | angstrom |  |  |  | matched | ABB3-local vs ABB3-predicted native; 198-CA framework fit; not Boltz2/paper-equivalent |
| scRMSD | hcdr3 | executed_computed | single-model ABB3-local | 1 | deterministic | t014sub_ig_hcdr3_best100_s022 | 1.4377 | angstrom |  |  |  | matched | ABB3-local vs ABB3-predicted native; 198-CA framework fit; not Boltz2/paper-equivalent |
| scRMSD | hcdr123 | executed_computed | single-model ABB3-local | 1 | deterministic | t014sub_ig_hcdr3_best100_s022 | 0.9954 | angstrom |  |  |  | matched | ABB3-local vs ABB3-predicted native; 198-CA framework fit; not Boltz2/paper-equivalent |
| scRMSD | fv | executed_computed | single-model ABB3-local | 1 | deterministic | t014sub_ig_hcdr3_best100_s022 | 0.3941 | angstrom |  |  |  | matched | ABB3-local vs ABB3-predicted native; 198-CA framework fit; not Boltz2/paper-equivalent |
| scRMSD | hcdr1 | executed_computed | single-model ABB3-local | 1 | deterministic | t014sub_ig_hcdr3_best100_s084 | 0.3131 | angstrom |  |  |  | matched | ABB3-local vs ABB3-predicted native; 198-CA framework fit; not Boltz2/paper-equivalent |
| scRMSD | hcdr2 | executed_computed | single-model ABB3-local | 1 | deterministic | t014sub_ig_hcdr3_best100_s084 | 0.5895 | angstrom |  |  |  | matched | ABB3-local vs ABB3-predicted native; 198-CA framework fit; not Boltz2/paper-equivalent |
| scRMSD | hcdr3 | executed_computed | single-model ABB3-local | 1 | deterministic | t014sub_ig_hcdr3_best100_s084 | 0.3791 | angstrom |  |  |  | matched | ABB3-local vs ABB3-predicted native; 198-CA framework fit; not Boltz2/paper-equivalent |
| scRMSD | hcdr123 | executed_computed | single-model ABB3-local | 1 | deterministic | t014sub_ig_hcdr3_best100_s084 | 0.4328 | angstrom |  |  |  | matched | ABB3-local vs ABB3-predicted native; 198-CA framework fit; not Boltz2/paper-equivalent |
| scRMSD | fv | executed_computed | single-model ABB3-local | 1 | deterministic | t014sub_ig_hcdr3_best100_s084 | 0.2496 | angstrom |  |  |  | matched | ABB3-local vs ABB3-predicted native; 198-CA framework fit; not Boltz2/paper-equivalent |
| scRMSD | hcdr1 | executed_computed | single-model ABB3-local | 1 | deterministic | t014sub_ig_hcdr3_best100_s035 | 0.2857 | angstrom |  |  |  | matched | ABB3-local vs ABB3-predicted native; 198-CA framework fit; not Boltz2/paper-equivalent |
| scRMSD | hcdr2 | executed_computed | single-model ABB3-local | 1 | deterministic | t014sub_ig_hcdr3_best100_s035 | 0.6823 | angstrom |  |  |  | matched | ABB3-local vs ABB3-predicted native; 198-CA framework fit; not Boltz2/paper-equivalent |
| scRMSD | hcdr3 | executed_computed | single-model ABB3-local | 1 | deterministic | t014sub_ig_hcdr3_best100_s035 | 1.7002 | angstrom |  |  |  | matched | ABB3-local vs ABB3-predicted native; 198-CA framework fit; not Boltz2/paper-equivalent |
| scRMSD | hcdr123 | executed_computed | single-model ABB3-local | 1 | deterministic | t014sub_ig_hcdr3_best100_s035 | 1.2028 | angstrom |  |  |  | matched | ABB3-local vs ABB3-predicted native; 198-CA framework fit; not Boltz2/paper-equivalent |
| scRMSD | fv | executed_computed | single-model ABB3-local | 1 | deterministic | t014sub_ig_hcdr3_best100_s035 | 0.497 | angstrom |  |  |  | matched | ABB3-local vs ABB3-predicted native; 198-CA framework fit; not Boltz2/paper-equivalent |
| scRMSD | hcdr1 | executed_computed | single-model ABB3-local | 1 | deterministic | t014sub_ig_hcdr123_1shot_s000 | 0.4307 | angstrom |  |  |  | matched | ABB3-local vs ABB3-predicted native; 198-CA framework fit; not Boltz2/paper-equivalent |
| scRMSD | hcdr2 | executed_computed | single-model ABB3-local | 1 | deterministic | t014sub_ig_hcdr123_1shot_s000 | 0.9522 | angstrom |  |  |  | matched | ABB3-local vs ABB3-predicted native; 198-CA framework fit; not Boltz2/paper-equivalent |
| scRMSD | hcdr3 | executed_computed | single-model ABB3-local | 1 | deterministic | t014sub_ig_hcdr123_1shot_s000 | 1.8501 | angstrom |  |  |  | matched | ABB3-local vs ABB3-predicted native; 198-CA framework fit; not Boltz2/paper-equivalent |
| scRMSD | hcdr123 | executed_computed | single-model ABB3-local | 1 | deterministic | t014sub_ig_hcdr123_1shot_s000 | 1.3549 | angstrom |  |  |  | matched | ABB3-local vs ABB3-predicted native; 198-CA framework fit; not Boltz2/paper-equivalent |
| scRMSD | fv | executed_computed | single-model ABB3-local | 1 | deterministic | t014sub_ig_hcdr123_1shot_s000 | 0.633 | angstrom |  |  |  | matched | ABB3-local vs ABB3-predicted native; 198-CA framework fit; not Boltz2/paper-equivalent |
| scRMSD | hcdr1 | executed_computed | single-model ABB3-local | 1 | deterministic | t014sub_ig_hcdr123_best100_s092 | 0.3849 | angstrom |  |  |  | matched | ABB3-local vs ABB3-predicted native; 198-CA framework fit; not Boltz2/paper-equivalent |
| scRMSD | hcdr2 | executed_computed | single-model ABB3-local | 1 | deterministic | t014sub_ig_hcdr123_best100_s092 | 0.7051 | angstrom |  |  |  | matched | ABB3-local vs ABB3-predicted native; 198-CA framework fit; not Boltz2/paper-equivalent |
| scRMSD | hcdr3 | executed_computed | single-model ABB3-local | 1 | deterministic | t014sub_ig_hcdr123_best100_s092 | 1.477 | angstrom |  |  |  | matched | ABB3-local vs ABB3-predicted native; 198-CA framework fit; not Boltz2/paper-equivalent |
| scRMSD | hcdr123 | executed_computed | single-model ABB3-local | 1 | deterministic | t014sub_ig_hcdr123_best100_s092 | 1.0751 | angstrom |  |  |  | matched | ABB3-local vs ABB3-predicted native; 198-CA framework fit; not Boltz2/paper-equivalent |
| scRMSD | fv | executed_computed | single-model ABB3-local | 1 | deterministic | t014sub_ig_hcdr123_best100_s092 | 0.4556 | angstrom |  |  |  | matched | ABB3-local vs ABB3-predicted native; 198-CA framework fit; not Boltz2/paper-equivalent |
| scRMSD | hcdr1 | executed_computed | single-model ABB3-local | 1 | deterministic | t014sub_ig_hcdr123_best100_s090 | 0.2722 | angstrom |  |  |  | matched | ABB3-local vs ABB3-predicted native; 198-CA framework fit; not Boltz2/paper-equivalent |
| scRMSD | hcdr2 | executed_computed | single-model ABB3-local | 1 | deterministic | t014sub_ig_hcdr123_best100_s090 | 0.7801 | angstrom |  |  |  | matched | ABB3-local vs ABB3-predicted native; 198-CA framework fit; not Boltz2/paper-equivalent |
| scRMSD | hcdr3 | executed_computed | single-model ABB3-local | 1 | deterministic | t014sub_ig_hcdr123_best100_s090 | 1.9005 | angstrom |  |  |  | matched | ABB3-local vs ABB3-predicted native; 198-CA framework fit; not Boltz2/paper-equivalent |
| scRMSD | hcdr123 | executed_computed | single-model ABB3-local | 1 | deterministic | t014sub_ig_hcdr123_best100_s090 | 1.3444 | angstrom |  |  |  | matched | ABB3-local vs ABB3-predicted native; 198-CA framework fit; not Boltz2/paper-equivalent |
| scRMSD | fv | executed_computed | single-model ABB3-local | 1 | deterministic | t014sub_ig_hcdr123_best100_s090 | 0.5624 | angstrom |  |  |  | matched | ABB3-local vs ABB3-predicted native; 198-CA framework fit; not Boltz2/paper-equivalent |
| scRMSD | hcdr1 | executed_computed | single-model ABB3-local | 1 | deterministic | t014sub_ig_hcdr123_best100_s023 | 0.4267 | angstrom |  |  |  | matched | ABB3-local vs ABB3-predicted native; 198-CA framework fit; not Boltz2/paper-equivalent |
| scRMSD | hcdr2 | executed_computed | single-model ABB3-local | 1 | deterministic | t014sub_ig_hcdr123_best100_s023 | 0.5872 | angstrom |  |  |  | matched | ABB3-local vs ABB3-predicted native; 198-CA framework fit; not Boltz2/paper-equivalent |
| scRMSD | hcdr3 | executed_computed | single-model ABB3-local | 1 | deterministic | t014sub_ig_hcdr123_best100_s023 | 1.7696 | angstrom |  |  |  | matched | ABB3-local vs ABB3-predicted native; 198-CA framework fit; not Boltz2/paper-equivalent |
| scRMSD | hcdr123 | executed_computed | single-model ABB3-local | 1 | deterministic | t014sub_ig_hcdr123_best100_s023 | 1.2446 | angstrom |  |  |  | matched | ABB3-local vs ABB3-predicted native; 198-CA framework fit; not Boltz2/paper-equivalent |
| scRMSD | fv | executed_computed | single-model ABB3-local | 1 | deterministic | t014sub_ig_hcdr123_best100_s023 | 0.5401 | angstrom |  |  |  | matched | ABB3-local vs ABB3-predicted native; 198-CA framework fit; not Boltz2/paper-equivalent |
| scRMSD | hcdr1 | executed_computed | single-model ABB3-local | 1 | deterministic | t014sub_ab_hcdr3_s02 | 0.2236 | angstrom |  |  |  | matched | ABB3-local vs ABB3-predicted native; 198-CA framework fit; not Boltz2/paper-equivalent |
| scRMSD | hcdr2 | executed_computed | single-model ABB3-local | 1 | deterministic | t014sub_ab_hcdr3_s02 | 0.1642 | angstrom |  |  |  | matched | ABB3-local vs ABB3-predicted native; 198-CA framework fit; not Boltz2/paper-equivalent |
| scRMSD | hcdr3 | executed_computed | single-model ABB3-local | 1 | deterministic | t014sub_ab_hcdr3_s02 | 1.1178 | angstrom |  |  |  | matched | ABB3-local vs ABB3-predicted native; 198-CA framework fit; not Boltz2/paper-equivalent |
| scRMSD | hcdr123 | executed_computed | single-model ABB3-local | 1 | deterministic | t014sub_ab_hcdr3_s02 | 0.7625 | angstrom |  |  |  | matched | ABB3-local vs ABB3-predicted native; 198-CA framework fit; not Boltz2/paper-equivalent |
| scRMSD | fv | executed_computed | single-model ABB3-local | 1 | deterministic | t014sub_ab_hcdr3_s02 | 0.2901 | angstrom |  |  |  | matched | ABB3-local vs ABB3-predicted native; 198-CA framework fit; not Boltz2/paper-equivalent |
| scRMSD | hcdr1 | executed_computed | single-model ABB3-local | 1 | deterministic | t014sub_ab_hcdr3_s11 | 0.2248 | angstrom |  |  |  | matched | ABB3-local vs ABB3-predicted native; 198-CA framework fit; not Boltz2/paper-equivalent |
| scRMSD | hcdr2 | executed_computed | single-model ABB3-local | 1 | deterministic | t014sub_ab_hcdr3_s11 | 0.1755 | angstrom |  |  |  | matched | ABB3-local vs ABB3-predicted native; 198-CA framework fit; not Boltz2/paper-equivalent |
| scRMSD | hcdr3 | executed_computed | single-model ABB3-local | 1 | deterministic | t014sub_ab_hcdr3_s11 | 1.514 | angstrom |  |  |  | matched | ABB3-local vs ABB3-predicted native; 198-CA framework fit; not Boltz2/paper-equivalent |
| scRMSD | hcdr123 | executed_computed | single-model ABB3-local | 1 | deterministic | t014sub_ab_hcdr3_s11 | 1.0247 | angstrom |  |  |  | matched | ABB3-local vs ABB3-predicted native; 198-CA framework fit; not Boltz2/paper-equivalent |
| scRMSD | fv | executed_computed | single-model ABB3-local | 1 | deterministic | t014sub_ab_hcdr3_s11 | 0.3785 | angstrom |  |  |  | matched | ABB3-local vs ABB3-predicted native; 198-CA framework fit; not Boltz2/paper-equivalent |
| scRMSD | hcdr1 | executed_computed | single-model ABB3-local | 1 | deterministic | t014sub_ab_hcdr3_s15 | 0.2602 | angstrom |  |  |  | matched | ABB3-local vs ABB3-predicted native; 198-CA framework fit; not Boltz2/paper-equivalent |
| scRMSD | hcdr2 | executed_computed | single-model ABB3-local | 1 | deterministic | t014sub_ab_hcdr3_s15 | 0.2045 | angstrom |  |  |  | matched | ABB3-local vs ABB3-predicted native; 198-CA framework fit; not Boltz2/paper-equivalent |
| scRMSD | hcdr3 | executed_computed | single-model ABB3-local | 1 | deterministic | t014sub_ab_hcdr3_s15 | 1.1235 | angstrom |  |  |  | matched | ABB3-local vs ABB3-predicted native; 198-CA framework fit; not Boltz2/paper-equivalent |
| scRMSD | hcdr123 | executed_computed | single-model ABB3-local | 1 | deterministic | t014sub_ab_hcdr3_s15 | 0.7721 | angstrom |  |  |  | matched | ABB3-local vs ABB3-predicted native; 198-CA framework fit; not Boltz2/paper-equivalent |
| scRMSD | fv | executed_computed | single-model ABB3-local | 1 | deterministic | t014sub_ab_hcdr3_s15 | 0.296 | angstrom |  |  |  | matched | ABB3-local vs ABB3-predicted native; 198-CA framework fit; not Boltz2/paper-equivalent |
| scRMSD | hcdr1 | executed_computed | single-model ABB3-local | 1 | deterministic | t014sub_ab_hcdr123_s02 | 0.4405 | angstrom |  |  |  | matched | ABB3-local vs ABB3-predicted native; 198-CA framework fit; not Boltz2/paper-equivalent |
| scRMSD | hcdr2 | executed_computed | single-model ABB3-local | 1 | deterministic | t014sub_ab_hcdr123_s02 | 0.3099 | angstrom |  |  |  | matched | ABB3-local vs ABB3-predicted native; 198-CA framework fit; not Boltz2/paper-equivalent |
| scRMSD | hcdr3 | executed_computed | single-model ABB3-local | 1 | deterministic | t014sub_ab_hcdr123_s02 | 1.1741 | angstrom |  |  |  | matched | ABB3-local vs ABB3-predicted native; 198-CA framework fit; not Boltz2/paper-equivalent |
| scRMSD | hcdr123 | executed_computed | single-model ABB3-local | 1 | deterministic | t014sub_ab_hcdr123_s02 | 0.8354 | angstrom |  |  |  | matched | ABB3-local vs ABB3-predicted native; 198-CA framework fit; not Boltz2/paper-equivalent |
| scRMSD | fv | executed_computed | single-model ABB3-local | 1 | deterministic | t014sub_ab_hcdr123_s02 | 0.3387 | angstrom |  |  |  | matched | ABB3-local vs ABB3-predicted native; 198-CA framework fit; not Boltz2/paper-equivalent |
| scRMSD | hcdr1 | executed_computed | single-model ABB3-local | 1 | deterministic | t014sub_ab_hcdr123_s01 | 0.5181 | angstrom |  |  |  | matched | ABB3-local vs ABB3-predicted native; 198-CA framework fit; not Boltz2/paper-equivalent |
| scRMSD | hcdr2 | executed_computed | single-model ABB3-local | 1 | deterministic | t014sub_ab_hcdr123_s01 | 0.3913 | angstrom |  |  |  | matched | ABB3-local vs ABB3-predicted native; 198-CA framework fit; not Boltz2/paper-equivalent |
| scRMSD | hcdr3 | executed_computed | single-model ABB3-local | 1 | deterministic | t014sub_ab_hcdr123_s01 | 1.6206 | angstrom |  |  |  | matched | ABB3-local vs ABB3-predicted native; 198-CA framework fit; not Boltz2/paper-equivalent |
| scRMSD | hcdr123 | executed_computed | single-model ABB3-local | 1 | deterministic | t014sub_ab_hcdr123_s01 | 1.1374 | angstrom |  |  |  | matched | ABB3-local vs ABB3-predicted native; 198-CA framework fit; not Boltz2/paper-equivalent |
| scRMSD | fv | executed_computed | single-model ABB3-local | 1 | deterministic | t014sub_ab_hcdr123_s01 | 0.4557 | angstrom |  |  |  | matched | ABB3-local vs ABB3-predicted native; 198-CA framework fit; not Boltz2/paper-equivalent |
| scRMSD | hcdr1 | executed_computed | single-model ABB3-local | 1 | deterministic | t014sub_ab_hcdr123_s03 | 0.6071 | angstrom |  |  |  | matched | ABB3-local vs ABB3-predicted native; 198-CA framework fit; not Boltz2/paper-equivalent |
| scRMSD | hcdr2 | executed_computed | single-model ABB3-local | 1 | deterministic | t014sub_ab_hcdr123_s03 | 0.5032 | angstrom |  |  |  | matched | ABB3-local vs ABB3-predicted native; 198-CA framework fit; not Boltz2/paper-equivalent |
| scRMSD | hcdr3 | executed_computed | single-model ABB3-local | 1 | deterministic | t014sub_ab_hcdr123_s03 | 1.6121 | angstrom |  |  |  | matched | ABB3-local vs ABB3-predicted native; 198-CA framework fit; not Boltz2/paper-equivalent |
| scRMSD | hcdr123 | executed_computed | single-model ABB3-local | 1 | deterministic | t014sub_ab_hcdr123_s03 | 1.1561 | angstrom |  |  |  | matched | ABB3-local vs ABB3-predicted native; 198-CA framework fit; not Boltz2/paper-equivalent |
| scRMSD | fv | executed_computed | single-model ABB3-local | 1 | deterministic | t014sub_ab_hcdr123_s03 | 0.4822 | angstrom |  |  |  | matched | ABB3-local vs ABB3-predicted native; 198-CA framework fit; not Boltz2/paper-equivalent |
| scRMSD | all | unavailable | boltz2 single-model | 15 |  | 15 panel jobs |  | angstrom |  | Boltz2 | Fv | unavailable | 15 jobs accepted/unknown after service pending; no results; no resubmit |


</details>


[Evaluation guide](../../README.md).
