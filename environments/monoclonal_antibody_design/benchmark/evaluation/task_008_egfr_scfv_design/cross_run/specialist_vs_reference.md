# Task 8: Antibody specialist vs reference — egfr scfv design

Task **8** · 2 Agent Scientist and 1 specialist scientific records · 3 linked chat records. Repeated tables and chat views retain their identities and are not counted as independent experiments.

[Published reference and metric definitions](../../../definitions/task_008_egfr_scfv_design/reference.md).

[Agent Scientist vs reference](agent_scientist_vs_reference.md) · [Antibody specialist vs reference](specialist_vs_reference.md) · [Agent Scientist vs antibody specialist](agent_scientist_vs_specialist.md)

## Best verified specialist results

**s18**: Own-backbone ProteinMPNN NLL **1.451** versus matched control 1.4692 NLL — **1.24% favorable score change**. Own-backbone ProteinMPNN NLL; accepted earlier output reused. Reference retains higher ipTM.

The highlighted result is metric-specific. The complete tables below include every available specialist workflow and saved revision; distinct protocols have separate leaders.

| Candidate | Metric | Matched reference | Specialist result | Candidate − reference | Favorable change |
|---|---|---|---|---|---|
| s18 | Own-backbone ProteinMPNN NLL (NLL) | 1.4692 | 1.451 | -0.0182 | 1.24% |

## Runs included

| Run / evidence record | Mode | Recorded status | Evidence type | Files |
|---|---|---|---|---|
| run_003_specialist_20261130 | specialist | completed | scientific record | [run](../../../../runs/task_008_egfr_scfv_design/run_003_specialist_20261130/run.json) · [config](../../../../config/tasks/task_008_egfr_scfv_design/run_003_specialist_20261130.json) · [results](../../../../results/task_008_egfr_scfv_design/run_003_specialist_20261130/REPORT.md) |
| run_005_antibody_tool_readiness_specialist_20261124 | specialist | partial | chat: task8_subagent_before_discovery_20261125T050234Z | [run](../../../../runs/task_008_egfr_scfv_design/run_005_antibody_tool_readiness_specialist_20261124/run.json) · [config](../../../../config/tasks/task_008_egfr_scfv_design/run_005_antibody_tool_readiness_specialist_20261124.json) · [results](../../../../results/task_008_egfr_scfv_design/run_005_antibody_tool_readiness_specialist_20261124/REPORT.md) |
| run_006_antibmpnn_result_review_specialist_20261125 | specialist | partial | chat: task8_subagent | [run](../../../../runs/task_008_egfr_scfv_design/run_006_antibmpnn_result_review_specialist_20261125/run.json) · [config](../../../../config/tasks/task_008_egfr_scfv_design/run_006_antibmpnn_result_review_specialist_20261125.json) · [results](../../../../results/task_008_egfr_scfv_design/run_006_antibmpnn_result_review_specialist_20261125/REPORT.md) |

Reference columns distinguish published literature values from executed native/parent controls. Leaders apply to the stated metric, predictor, construct and sample scope. Score changes are computational results.

## Workflow outcomes

### run_003_specialist_20261130

[Scientific report](../../../../results/task_008_egfr_scfv_design/run_003_specialist_20261130/scientific_report.md).

Saved shortlist, first five rows (original selection order).

| rank | candidate_id | parent | sample | rank_score | eligible | exclusion_reason | n_mutations | mutations | cdr_recovery |
|---|---|---|---|---|---|---|---|---|---|
| 1 | s15 | reference_cetuximab_scFv | 15 | 85.1182 | yes |  | 14 | L99Y T100Y E105D A107D T165N N166Y I167L E187Q N225S N226Y N227Y W228S P229M T230W | 0.72 |
| 2 | s18 | reference_cetuximab_scFv | 18 | 79.0399 | yes |  | 18 | N31T S53Y G54D A98D L99R T100D E105T A107D T165N N166Y I167L E187Q N225S N226Y N227Y W228S P229M T230W | 0.64 |
| 3 | s14 | reference_cetuximab_scFv | 14 | 75.059 | yes |  | 17 | S53W G54D L99Y T100Y E105D A107D G164S T165N N166Y I167L E187Q N225S N226Y N227A W228S P229M T230W | 0.6599999999999999 |
| 4 | s06 | reference_cetuximab_scFv | 6 | 73.5884 | yes |  | 19 | S53W A98D L99Y T100Y D103Y E105D A107D Y108F G164S T165N N166Y I167L E187Q N225S N226Y N227Y W228S P229M T230W | 0.62 |
| 5 | s08 | reference_cetuximab_scFv | 8 | 62.5523 | yes |  | 17 | S53W G54D L99R T100D Y101P E105D A107D T165N N166Y I167L E187Q N225Y N226Y N227Y W228S P229M T230W | 0.6599999999999999 |

[Complete shortlist](../../../../results/task_008_egfr_scfv_design/run_003_specialist_20261130/shortlist.csv).

## Highlighted endpoint

![Specialist computational results](figures/specialist_results.png)

## Complete benchmark tables

Each table preserves its original columns, units, sampling labels and comparison scope. Named revisions are retained as revisions, not additional experiments. Chat-observed tables document saved evidence and do not independently establish who generated it.

<details>
<summary>Table 1: scientific table — 7 rows</summary>


Records: `run_003_specialist_20261130`.


[benchmark_comparison.csv](../../../../results/task_008_egfr_scfv_design/run_003_specialist_20261130/benchmark_comparison.csv). Byte-identical copies are displayed once.


| metric | published_min | published_max | published_scope | executed_reference | executed_best_candidate | executed_scope | note |
|---|---|---|---|---|---|---|---|
| Molecular weight (Da) | 25714.1494 | 25929.3209 | catalog 21 whole sequence | 25831.53834 | 26146.90714 | this run whole scFv (E12) | executed values outside catalog range; distinct calculation |
| Isoelectric point (pH) | 4.969796944 | 7.80791111 | catalog 21 whole sequence | 7.9108452341 | 7.2759788958 | this run whole scFv (E12) | executed values; distinct calculation |
| ESMFold pLDDT (0-100) | 82.39856752 | 83.71150302 | catalog whole structure | 85.4 | 85.84 | this run whole scFv | catalog whole-structure range |
| ESMFold pLDDT (0-100) | 83.75149336 | 86.74728535 | catalog source-annotated domains | n/a | n/a | this run VH/VL domains | catalog domain range; domain values in metrics.json |
| ProteinMPNN original-sequence score (NLL) | 1.4344 | 1.4958 | catalog sequence on own ESMFold | 1.4692 | 1.451 | this run own-backbone | lower better; matched scope |
| ProteinMPNN redesigned-sequence score | 0.7567 | 0.78516 | catalog separate redesign | n/a | n/a | not executed | catalog-only separate calculation |
| ProteinMPNN sequence recovery (raw) | 0.49875 | 0.52987 | catalog redesign calculation | n/a | n/a | not executed | catalog-only |


</details>


[Evaluation guide](../../README.md).
