# Task 6: Antibody specialist vs reference — vhh ha rsv fixed framework design

Task **6** · 1 Agent Scientist and 1 specialist scientific records · 2 linked chat records. Repeated tables and chat views retain their identities and are not counted as independent experiments.

[Published reference and metric definitions](../../../definitions/task_006_vhh_ha_rsv_fixed_framework_design/reference.md).

[Agent Scientist vs reference](agent_scientist_vs_reference.md) · [Antibody specialist vs reference](specialist_vs_reference.md) · [Agent Scientist vs antibody specialist](agent_scientist_vs_specialist.md)

## Best verified specialist results

**antibmpnn_10**: OASis Identity **0.714286** versus matched control 0.613445 0-1 — **16.44% favorable score change**. BioPhi OASis Identity versus the 3EAK scaffold; sequence descriptor.

The highlighted result is metric-specific. The complete tables below include every available specialist workflow and saved revision; distinct protocols have separate leaders.

| Candidate | Metric | Matched reference | Specialist result | Candidate − reference | Favorable change |
|---|---|---|---|---|---|
| antibmpnn_10 | OASis Identity (0-1) | 0.613445 | 0.714286 | +0.10084 | 16.44% |

## Runs included

| Run / evidence record | Mode | Recorded status | Evidence type | Files |
|---|---|---|---|---|
| run_001_specialist_20261130 | specialist | completed | scientific record | [run](../../../../runs/task_006_vhh_ha_rsv_fixed_framework_design/run_001_specialist_20261130/run.json) · [config](../../../../config/tasks/task_006_vhh_ha_rsv_fixed_framework_design/run_001_specialist_20261130.json) · [results](../../../../results/task_006_vhh_ha_rsv_fixed_framework_design/run_001_specialist_20261130/REPORT.md) |
| run_003_antibmpnn_vhh_specialist_20261124 | specialist | partial | chat: task6_subagent_before_discovery_20261125T050234Z | [run](../../../../runs/task_006_vhh_ha_rsv_fixed_framework_design/run_003_antibmpnn_vhh_specialist_20261124/run.json) · [config](../../../../config/tasks/task_006_vhh_ha_rsv_fixed_framework_design/run_003_antibmpnn_vhh_specialist_20261124.json) · [results](../../../../results/task_006_vhh_ha_rsv_fixed_framework_design/run_003_antibmpnn_vhh_specialist_20261124/REPORT.md) |
| run_004_antibmpnn_vhh_review_specialist_20261125 | specialist | partial | chat: task6_subagent | [run](../../../../runs/task_006_vhh_ha_rsv_fixed_framework_design/run_004_antibmpnn_vhh_review_specialist_20261125/run.json) · [config](../../../../config/tasks/task_006_vhh_ha_rsv_fixed_framework_design/run_004_antibmpnn_vhh_review_specialist_20261125.json) · [results](../../../../results/task_006_vhh_ha_rsv_fixed_framework_design/run_004_antibmpnn_vhh_review_specialist_20261125/REPORT.md) |

Reference columns distinguish published literature values from executed native/parent controls. Leaders apply to the stated metric, predictor, construct and sample scope. Score changes are computational results.

## Workflow outcomes

### run_001_specialist_20261130

[Scientific report](../../../../results/task_006_vhh_ha_rsv_fixed_framework_design/run_001_specialist_20261130/scientific_report.md).

Saved shortlist, first five rows (original selection order).

| campaign | rank | candidate_id | branch | mean_rank_score | rank_sap | rank_humanness | rank_interface_energy | rank_specificity | sap |
|---|---|---|---|---|---|---|---|---|---|
| HA | 1 | antibmpnn_11 | antibmpnn_frozen_backbone | 4.5 | 9 | 4 | 1 | 4 | -0.4936212598425197 |
| HA | 2 | antibmpnn_15 | antibmpnn_frozen_backbone | 7.0 | 4 | 11 | 7 | 6 | -0.5295141732283465 |
| HA | 3 | antibmpnn_10 | antibmpnn_frozen_backbone | 7.5 | 11 | 1 | 6 | 12 | -0.48081653543307085 |
| HA | 4 | antibmpnn_13 | antibmpnn_frozen_backbone | 7.5 | 8 | 2 | 9 | 11 | -0.5008527559055118 |
| HA | 5 | antibmpnn_12 | antibmpnn_frozen_backbone | 7.75 | 1 | 3 | 11 | 16 | -0.5843874015748032 |

[Complete shortlist](../../../../results/task_006_vhh_ha_rsv_fixed_framework_design/run_001_specialist_20261130/shortlist.csv).

## Highlighted endpoint

![Specialist computational results](figures/specialist_results.png)

## Complete benchmark tables

Each table preserves its original columns, units, sampling labels and comparison scope. Named revisions are retained as revisions, not additional experiments. Chat-observed tables document saved evidence and do not independently establish who generated it.

<details>
<summary>Table 1: scientific table — 156 rows</summary>


Records: `run_001_specialist_20261130`.


[benchmark_comparison.csv](../../../../results/task_006_vhh_ha_rsv_fixed_framework_design/run_001_specialist_20261130/benchmark_comparison.csv). Byte-identical copies are displayed once.


| scope | candidate_id | campaign | metric | reference_value | computed_value | direction | source | published_win |
|---|---|---|---|---|---|---|---|---|
| matched parent within this execution | antibmpnn_00 | HA | OASis Identity | 0.6134453781512605 | 0.680672268907563 | higher | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_00 | HA | Aggrescan3D native mean | -0.5044417322834646 | -0.5119362204724409 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_00 | HA | PRODIGY on-target dG | -17.1 | -15.7 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_00 | RSV | OASis Identity | 0.6134453781512605 | 0.680672268907563 | higher | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_00 | RSV | Aggrescan3D native mean | -0.5044417322834646 | -0.5119362204724409 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_00 | RSV | PRODIGY on-target dG | -15.9 | -14.6 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_01 | HA | OASis Identity | 0.6134453781512605 | 0.6722689075630253 | higher | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_01 | HA | Aggrescan3D native mean | -0.5044417322834646 | -0.4171141732283465 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_01 | HA | PRODIGY on-target dG | -17.1 | -17.6 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_01 | RSV | OASis Identity | 0.6134453781512605 | 0.6722689075630253 | higher | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_01 | RSV | Aggrescan3D native mean | -0.5044417322834646 | -0.4171141732283465 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_01 | RSV | PRODIGY on-target dG | -15.9 | -15.4 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_02 | HA | OASis Identity | 0.6134453781512605 | 0.6890756302521008 | higher | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_02 | HA | Aggrescan3D native mean | -0.5044417322834646 | -0.5584661417322835 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_02 | HA | PRODIGY on-target dG | -17.1 | -15.9 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_02 | RSV | OASis Identity | 0.6134453781512605 | 0.6890756302521008 | higher | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_02 | RSV | Aggrescan3D native mean | -0.5044417322834646 | -0.5584661417322835 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_02 | RSV | PRODIGY on-target dG | -15.9 | -14.8 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_03 | HA | OASis Identity | 0.6134453781512605 | 0.6386554621848739 | higher | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_03 | HA | Aggrescan3D native mean | -0.5044417322834646 | -0.45656062992125984 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_03 | HA | PRODIGY on-target dG | -17.1 | -18.0 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_03 | RSV | OASis Identity | 0.6134453781512605 | 0.6386554621848739 | higher | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_03 | RSV | Aggrescan3D native mean | -0.5044417322834646 | -0.45656062992125984 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_03 | RSV | PRODIGY on-target dG | -15.9 | -14.4 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_04 | HA | OASis Identity | 0.6134453781512605 | 0.6554621848739496 | higher | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_04 | HA | Aggrescan3D native mean | -0.5044417322834646 | -0.3764275590551181 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_04 | HA | PRODIGY on-target dG | -17.1 | -17.4 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_04 | RSV | OASis Identity | 0.6134453781512605 | 0.6554621848739496 | higher | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_04 | RSV | Aggrescan3D native mean | -0.5044417322834646 | -0.3764275590551181 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_04 | RSV | PRODIGY on-target dG | -15.9 | -15.5 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_05 | HA | OASis Identity | 0.6134453781512605 | 0.6554621848739496 | higher | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_05 | HA | Aggrescan3D native mean | -0.5044417322834646 | -0.5123275590551182 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_05 | HA | PRODIGY on-target dG | -17.1 | -16.2 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_05 | RSV | OASis Identity | 0.6134453781512605 | 0.6554621848739496 | higher | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_05 | RSV | Aggrescan3D native mean | -0.5044417322834646 | -0.5123275590551182 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_05 | RSV | PRODIGY on-target dG | -15.9 | -15.7 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_06 | HA | OASis Identity | 0.6134453781512605 | 0.6722689075630253 | higher | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_06 | HA | Aggrescan3D native mean | -0.5044417322834646 | -0.4562511811023622 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_06 | HA | PRODIGY on-target dG | -17.1 | -16.8 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_06 | RSV | OASis Identity | 0.6134453781512605 | 0.6722689075630253 | higher | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_06 | RSV | Aggrescan3D native mean | -0.5044417322834646 | -0.4562511811023622 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_06 | RSV | PRODIGY on-target dG | -15.9 | -14.8 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_07 | HA | OASis Identity | 0.6134453781512605 | 0.6470588235294118 | higher | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_07 | HA | Aggrescan3D native mean | -0.5044417322834646 | -0.4830236220472441 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_07 | HA | PRODIGY on-target dG | -17.1 | -12.5 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_07 | RSV | OASis Identity | 0.6134453781512605 | 0.6470588235294118 | higher | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_07 | RSV | Aggrescan3D native mean | -0.5044417322834646 | -0.4830236220472441 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_07 | RSV | PRODIGY on-target dG | -15.9 | -15.9 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_08 | HA | OASis Identity | 0.6134453781512605 | 0.6722689075630253 | higher | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_08 | HA | Aggrescan3D native mean | -0.5044417322834646 | -0.5254653543307086 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_08 | HA | PRODIGY on-target dG | -17.1 | -15.7 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_08 | RSV | OASis Identity | 0.6134453781512605 | 0.6722689075630253 | higher | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_08 | RSV | Aggrescan3D native mean | -0.5044417322834646 | -0.5254653543307086 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_08 | RSV | PRODIGY on-target dG | -15.9 | -15.7 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_09 | HA | OASis Identity | 0.6134453781512605 | 0.6890756302521008 | higher | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_09 | HA | Aggrescan3D native mean | -0.5044417322834646 | -0.4655275590551181 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_09 | HA | PRODIGY on-target dG | -17.1 | -17.4 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_09 | RSV | OASis Identity | 0.6134453781512605 | 0.6890756302521008 | higher | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_09 | RSV | Aggrescan3D native mean | -0.5044417322834646 | -0.4655275590551181 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_09 | RSV | PRODIGY on-target dG | -15.9 | -16.1 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_10 | HA | OASis Identity | 0.6134453781512605 | 0.7142857142857143 | higher | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_10 | HA | Aggrescan3D native mean | -0.5044417322834646 | -0.48081653543307085 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_10 | HA | PRODIGY on-target dG | -17.1 | -17.3 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_10 | RSV | OASis Identity | 0.6134453781512605 | 0.7142857142857143 | higher | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_10 | RSV | Aggrescan3D native mean | -0.5044417322834646 | -0.48081653543307085 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_10 | RSV | PRODIGY on-target dG | -15.9 | -15.9 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_11 | HA | OASis Identity | 0.6134453781512605 | 0.6890756302521008 | higher | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_11 | HA | Aggrescan3D native mean | -0.5044417322834646 | -0.4936212598425197 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_11 | HA | PRODIGY on-target dG | -17.1 | -18.9 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_11 | RSV | OASis Identity | 0.6134453781512605 | 0.6890756302521008 | higher | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_11 | RSV | Aggrescan3D native mean | -0.5044417322834646 | -0.4936212598425197 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_11 | RSV | PRODIGY on-target dG | -15.9 | -15.2 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_12 | HA | OASis Identity | 0.6134453781512605 | 0.6890756302521008 | higher | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_12 | HA | Aggrescan3D native mean | -0.5044417322834646 | -0.5843874015748032 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_12 | HA | PRODIGY on-target dG | -17.1 | -16.0 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_12 | RSV | OASis Identity | 0.6134453781512605 | 0.6890756302521008 | higher | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_12 | RSV | Aggrescan3D native mean | -0.5044417322834646 | -0.5843874015748032 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_12 | RSV | PRODIGY on-target dG | -15.9 | -15.2 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_13 | HA | OASis Identity | 0.6134453781512605 | 0.6890756302521008 | higher | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_13 | HA | Aggrescan3D native mean | -0.5044417322834646 | -0.5008527559055118 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_13 | HA | PRODIGY on-target dG | -17.1 | -16.3 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_13 | RSV | OASis Identity | 0.6134453781512605 | 0.6890756302521008 | higher | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_13 | RSV | Aggrescan3D native mean | -0.5044417322834646 | -0.5008527559055118 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_13 | RSV | PRODIGY on-target dG | -15.9 | -14.9 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_14 | HA | OASis Identity | 0.6134453781512605 | 0.680672268907563 | higher | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_14 | HA | Aggrescan3D native mean | -0.5044417322834646 | -0.5567133858267717 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_14 | HA | PRODIGY on-target dG | -17.1 | -16.0 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_14 | RSV | OASis Identity | 0.6134453781512605 | 0.680672268907563 | higher | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_14 | RSV | Aggrescan3D native mean | -0.5044417322834646 | -0.5567133858267717 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_14 | RSV | PRODIGY on-target dG | -15.9 | -15.7 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_15 | HA | OASis Identity | 0.6134453781512605 | 0.6722689075630253 | higher | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_15 | HA | Aggrescan3D native mean | -0.5044417322834646 | -0.5295141732283465 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_15 | HA | PRODIGY on-target dG | -17.1 | -17.1 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_15 | RSV | OASis Identity | 0.6134453781512605 | 0.6722689075630253 | higher | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_15 | RSV | Aggrescan3D native mean | -0.5044417322834646 | -0.5295141732283465 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | antibmpnn_15 | RSV | PRODIGY on-target dG | -15.9 | -13.9 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | nanobody_ha_0 | HA | OASis Identity | 0.6134453781512605 | 0.6761904761904762 | higher | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | nanobody_ha_0 | HA | Aggrescan3D native mean | -0.5044417322834646 | -0.24659646017699116 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | nanobody_ha_0 | HA | PRODIGY on-target dG | -17.1 | -6.3 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | nanobody_ha_1 | HA | OASis Identity | 0.6134453781512605 | 0.6513761467889908 | higher | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | nanobody_ha_1 | HA | Aggrescan3D native mean | -0.5044417322834646 | -0.23547264957264957 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | nanobody_ha_1 | HA | PRODIGY on-target dG | -17.1 | -6.5 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | nanobody_ha_2 | HA | OASis Identity | 0.6134453781512605 | 0.6339285714285714 | higher | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | nanobody_ha_2 | HA | Aggrescan3D native mean | -0.5044417322834646 | -0.20789083333333333 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | nanobody_ha_2 | HA | PRODIGY on-target dG | -17.1 | -5.6 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | nanobody_ha_3 | HA | OASis Identity | 0.6134453781512605 | 0.6339285714285714 | higher | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | nanobody_ha_3 | HA | Aggrescan3D native mean | -0.5044417322834646 | -0.21567666666666666 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | nanobody_ha_3 | HA | PRODIGY on-target dG | -17.1 | -5.8 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | nanobody_ha_4 | HA | OASis Identity | 0.6134453781512605 | 0.6283185840707964 | higher | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | nanobody_ha_4 | HA | Aggrescan3D native mean | -0.5044417322834646 | -0.22590413223140499 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | nanobody_ha_4 | HA | PRODIGY on-target dG | -17.1 | -7.0 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | nanobody_ha_5 | HA | OASis Identity | 0.6134453781512605 | 0.6574074074074074 | higher | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | nanobody_ha_5 | HA | Aggrescan3D native mean | -0.5044417322834646 | -0.22155775862068966 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | nanobody_ha_5 | HA | PRODIGY on-target dG | -17.1 | -7.8 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | nanobody_ha_6 | HA | OASis Identity | 0.6134453781512605 | 0.6761904761904762 | higher | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | nanobody_ha_6 | HA | Aggrescan3D native mean | -0.5044417322834646 | -0.24859911504424778 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | nanobody_ha_6 | HA | PRODIGY on-target dG | -17.1 | -5.0 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | nanobody_ha_7 | HA | OASis Identity | 0.6134453781512605 | 0.6635514018691588 | higher | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | nanobody_ha_7 | HA | Aggrescan3D native mean | -0.5044417322834646 | -0.24301391304347827 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | nanobody_ha_7 | HA | PRODIGY on-target dG | -17.1 | -5.5 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | nanobody_ha_8 | HA | OASis Identity | 0.6134453781512605 | 0.6339285714285714 | higher | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | nanobody_ha_8 | HA | Aggrescan3D native mean | -0.5044417322834646 | -0.22687833333333335 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | nanobody_ha_8 | HA | PRODIGY on-target dG | -17.1 | -6.3 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | nanobody_ha_9 | HA | OASis Identity | 0.6134453781512605 | 0.6635514018691588 | higher | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | nanobody_ha_9 | HA | Aggrescan3D native mean | -0.5044417322834646 | -0.23728173913043477 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | nanobody_ha_9 | HA | PRODIGY on-target dG | -17.1 | -5.8 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | nanobody_rsva_0 | RSV | OASis Identity | 0.6134453781512605 | 0.6761904761904762 | higher | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | nanobody_rsva_0 | RSV | Aggrescan3D native mean | -0.5044417322834646 | -0.26380442477876104 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | nanobody_rsva_0 | RSV | PRODIGY on-target dG | -15.9 | -7.5 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | nanobody_rsva_1 | RSV | OASis Identity | 0.6134453781512605 | 0.6761904761904762 | higher | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | nanobody_rsva_1 | RSV | Aggrescan3D native mean | -0.5044417322834646 | -0.24268318584070797 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | nanobody_rsva_1 | RSV | PRODIGY on-target dG | -15.9 | -6.1 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | nanobody_rsva_2 | RSV | OASis Identity | 0.6134453781512605 | 0.6454545454545455 | higher | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | nanobody_rsva_2 | RSV | Aggrescan3D native mean | -0.5044417322834646 | -0.2416135593220339 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | nanobody_rsva_2 | RSV | PRODIGY on-target dG | -15.9 | -8.2 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | nanobody_rsva_3 | RSV | OASis Identity | 0.6134453781512605 | 0.6635514018691588 | higher | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | nanobody_rsva_3 | RSV | Aggrescan3D native mean | -0.5044417322834646 | -0.22146695652173912 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | nanobody_rsva_3 | RSV | PRODIGY on-target dG | -15.9 | -7.9 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | nanobody_rsva_4 | RSV | OASis Identity | 0.6134453781512605 | 0.6761904761904762 | higher | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | nanobody_rsva_4 | RSV | Aggrescan3D native mean | -0.5044417322834646 | -0.24331061946902655 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | nanobody_rsva_4 | RSV | PRODIGY on-target dG | -15.9 | -9.0 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | nanobody_rsva_5 | RSV | OASis Identity | 0.6134453781512605 | 0.6339285714285714 | higher | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | nanobody_rsva_5 | RSV | Aggrescan3D native mean | -0.5044417322834646 | -0.23978166666666667 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | nanobody_rsva_5 | RSV | PRODIGY on-target dG | -15.9 | -8.5 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | nanobody_rsva_6 | RSV | OASis Identity | 0.6134453781512605 | 0.6513761467889908 | higher | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | nanobody_rsva_6 | RSV | Aggrescan3D native mean | -0.5044417322834646 | -0.2278905982905983 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | nanobody_rsva_6 | RSV | PRODIGY on-target dG | -15.9 | -7.7 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | nanobody_rsva_7 | RSV | OASis Identity | 0.6134453781512605 | 0.6283185840707964 | higher | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | nanobody_rsva_7 | RSV | Aggrescan3D native mean | -0.5044417322834646 | -0.2095206611570248 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | nanobody_rsva_7 | RSV | PRODIGY on-target dG | -15.9 | -6.0 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | nanobody_rsva_8 | RSV | OASis Identity | 0.6134453781512605 | 0.6513761467889908 | higher | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | nanobody_rsva_8 | RSV | Aggrescan3D native mean | -0.5044417322834646 | -0.24066324786324786 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | nanobody_rsva_8 | RSV | PRODIGY on-target dG | -15.9 | -7.1 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | nanobody_rsva_9 | RSV | OASis Identity | 0.6134453781512605 | 0.6283185840707964 | higher | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | nanobody_rsva_9 | RSV | Aggrescan3D native mean | -0.5044417322834646 | -0.23274710743801655 | lower | property_predictions.csv and original metrics.json | not established |
| matched parent within this execution | nanobody_rsva_9 | RSV | PRODIGY on-target dG | -15.9 | -8.8 | lower | property_predictions.csv and original metrics.json | not established |


</details>


[Evaluation guide](../../README.md).
