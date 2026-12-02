# Task 16: Antibody specialist vs reference — tslp igdesign cdr redesign

Task **16** · 1 specialist scientific records · 2 linked chat records. Repeated tables and chat views retain their identities and are not counted as independent experiments.

[Published reference and metric definitions](../../../definitions/task_016_tslp_igdesign_cdr_redesign/reference.md).

[Antibody specialist vs reference](specialist_vs_reference.md)

## Best verified specialist results

**hcdr3_04**: ESMFold HCDR3 scRMSD **1.42496** versus matched control 4.60707 angstrom — **69.07% favorable score change**. Local ESMFold, same native control; predictor-specific structural comparison.

The highlighted result is metric-specific. The complete tables below include every available specialist workflow and saved revision; distinct protocols have separate leaders.

| Candidate | Metric | Matched reference | Specialist result | Candidate − reference | Favorable change |
|---|---|---|---|---|---|
| hcdr3_04 | ESMFold HCDR3 scRMSD (angstrom) | 4.60707 | 1.42496 | -3.18211 | 69.07% |

## Runs included

| Run / evidence record | Mode | Recorded status | Evidence type | Files |
|---|---|---|---|---|
| run_001_specialist_20261130 | specialist | completed | scientific record | [run](../../../../runs/task_016_tslp_igdesign_cdr_redesign/run_001_specialist_20261130/run.json) · [config](../../../../config/tasks/task_016_tslp_igdesign_cdr_redesign/run_001_specialist_20261130.json) · [results](../../../../results/task_016_tslp_igdesign_cdr_redesign/run_001_specialist_20261130/REPORT.md) |
| run_003_igdesign_abb2_abb3_specialist_20261128 | specialist | partial | chat: task16_subagent | [run](../../../../runs/task_016_tslp_igdesign_cdr_redesign/run_003_igdesign_abb2_abb3_specialist_20261128/run.json) · [config](../../../../config/tasks/task_016_tslp_igdesign_cdr_redesign/run_003_igdesign_abb2_abb3_specialist_20261128.json) · [results](../../../../results/task_016_tslp_igdesign_cdr_redesign/run_003_igdesign_abb2_abb3_specialist_20261128/REPORT.md) |

Reference columns distinguish published literature values from executed native/parent controls. Leaders apply to the stated metric, predictor, construct and sample scope. Score changes are computational results.

## Linked chat evidence

| Run / evidence record | Mode | Recorded status | Evidence type | Files |
|---|---|---|---|---|
| run_002_igdesign_boltz2_normal_20261112 | Agent Scientist | partial | chat: task16 | [run](../../../../runs/task_016_tslp_igdesign_cdr_redesign/run_002_igdesign_boltz2_normal_20261112/run.json) · [config](../../../../config/tasks/task_016_tslp_igdesign_cdr_redesign/run_002_igdesign_boltz2_normal_20261112.json) · [results](../../../../results/task_016_tslp_igdesign_cdr_redesign/run_002_igdesign_boltz2_normal_20261112/REPORT.md) |

## Workflow outcomes

### run_001_specialist_20261130

[Scientific report](../../../../results/task_016_tslp_igdesign_cdr_redesign/run_001_specialist_20261130/scientific_report.md).

Saved shortlist, first five rows (original selection order).

| candidate_id | scope | rank | total_ce | ESMFold_hcdr1_scrmsd | ESMFold_hcdr2_scrmsd | ESMFold_hcdr3_scrmsd | ESMFold_hcdr123_scrmsd | ESMFold_fv_scrmsd | ABB2_hcdr1_scrmsd |
|---|---|---|---|---|---|---|---|---|---|
| hcdr3_05 | HCDR3 | 1 | 0.747 | 0.3798 | 0.7436 | 1.465 | 1.1039 | 0.6078 | 0.4504 |
| hcdr3_04 | HCDR3 | 2 | 0.7404 | 0.3142 | 0.696 | 1.425 | 1.0644 | 0.5882 | 0.504 |
| hcdr3_03 | HCDR3 | 3 | 0.724 | 0.3604 | 0.7535 | 1.719 | 1.2688 | 0.6507 | 0.5086 |
| hcdr123_04 | HCDR123 | 4 | 1.2374999999999998 | 0.3135 | 0.6731 | 1.4413 | 1.0712 | 0.5973 | 0.5974 |
| hcdr3_01 | HCDR3 | 5 | 0.6852 | 0.3689 | 0.6992 | 1.4459 | 1.083 | 0.6028 | 0.5507 |

[Complete shortlist](../../../../results/task_016_tslp_igdesign_cdr_redesign/run_001_specialist_20261130/shortlist.csv).

## Highlighted endpoint

![Specialist computational results](figures/specialist_results.png)

## Complete benchmark tables

Each table preserves its original columns, units, sampling labels and comparison scope. Named revisions are retained as revisions, not additional experiments. Chat-observed tables document saved evidence and do not independently establish who generated it.

<details>
<summary>Table 1: scientific table — 22 rows</summary>


Records: `run_001_specialist_20261130`, `run_003_igdesign_abb2_abb3_specialist_20261128`.


[benchmark_comparison.csv](../../../../results/task_016_tslp_igdesign_cdr_redesign/run_001_specialist_20261130/benchmark_comparison.csv). Byte-identical copies are displayed once.


| predictor | metric | published_value_A | executed_value_A | executed_scope | delta_A | comparability | verdict |
|---|---|---|---|---|---|---|---|
| ESMFold | hcdr1_scrmsd | 0.7065 | 0.4718 | reference positive control, this run | -0.2347 | conditionally comparable | protocol_difference |
| ESMFold | hcdr2_scrmsd | 1.1262 | 0.7689 | reference positive control, this run | -0.3573 | conditionally comparable | protocol_difference |
| ESMFold | hcdr3_scrmsd | 4.6754 | 4.6071 | reference positive control, this run | -0.0683 | matched | supports_match |
| ESMFold | hcdr123_scrmsd | 3.3217 | 3.2373 | reference positive control, this run | -0.0844 | matched | supports_match |
| ESMFold | fv_scrmsd | 1.3585 | 1.292 | reference positive control, this run | -0.0665 | matched | supports_match |
| ABB2 | hcdr1_scrmsd | 0.3149 | 0.343 | reference positive control, this run | 0.0281 | matched | supports_match |
| ABB2 | hcdr2_scrmsd | 0.5185 | 0.4326 | reference positive control, this run | -0.0859 | matched | supports_match |
| ABB2 | hcdr3_scrmsd | 0.5838 | 1.0279 | reference positive control, this run | 0.4441 | conditionally comparable | protocol_difference |
| ABB2 | hcdr123_scrmsd | 0.5098 | 0.768 | reference positive control, this run | 0.2582 | conditionally comparable | protocol_difference |
| ABB2 | fv_scrmsd | 0.3738 | 0.4443 | reference positive control, this run | 0.0705 | matched | supports_match |
| ABB3 | hcdr1_scrmsd | 0.6294 | 0.9229 | reference positive control, this run | 0.2935 | conditionally comparable | protocol_difference |
| ABB3 | hcdr2_scrmsd | 0.65 | 0.7688 | reference positive control, this run | 0.1188 | conditionally comparable | protocol_difference |
| ABB3 | hcdr3_scrmsd | 2.2169 | 1.8688 | reference positive control, this run | -0.3481 | conditionally comparable | protocol_difference |
| ABB3 | hcdr123_scrmsd | 1.6091 | 1.436 | reference positive control, this run | -0.1731 | conditionally comparable | protocol_difference |
| ABB3 | fv_scrmsd | 0.7503 | 0.766 | reference positive control, this run | 0.0157 | matched | supports_match |
| ABB3-LM | hcdr1_scrmsd | 0.8363 | 1.2384 | reference positive control, this run | 0.4021 | conditionally comparable | protocol_difference |
| ABB3-LM | hcdr2_scrmsd | 0.6691 | 0.8767 | reference positive control, this run | 0.2076 | conditionally comparable | protocol_difference |
| ABB3-LM | hcdr3_scrmsd | 2.3307 | 1.9994 | reference positive control, this run | -0.3313 | conditionally comparable | protocol_difference |
| ABB3-LM | hcdr123_scrmsd | 1.7101 | 1.5901 | reference positive control, this run | -0.12 | conditionally comparable | protocol_difference |
| ABB3-LM | fv_scrmsd | 0.7559 | 0.8478 | reference positive control, this run | 0.0919 | matched | supports_match |
| IgDesign | 1shot_aar | not_released | 0.7611111111111111 | HCDR123 |  | no_published_value | new_measurement |
| IgDesign | best100_aar | not_released | 0.8055555555555555 | HCDR123 |  | no_published_value | new_measurement |


</details>


[Evaluation guide](../../README.md).
