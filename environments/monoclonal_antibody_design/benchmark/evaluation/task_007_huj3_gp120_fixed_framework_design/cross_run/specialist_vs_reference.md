# Task 7: Antibody specialist vs reference — huj3 gp120 fixed framework design

Task **7** · 1 Agent Scientist and 1 specialist scientific records · 2 linked chat records. Repeated tables and chat views retain their identities and are not counted as independent experiments.

[Published reference and metric definitions](../../../definitions/task_007_huj3_gp120_fixed_framework_design/reference.md).

[Agent Scientist vs reference](agent_scientist_vs_reference.md) · [Antibody specialist vs reference](specialist_vs_reference.md) · [Agent Scientist vs antibody specialist](agent_scientist_vs_specialist.md)

## Best verified specialist results

Huj3 physicochemical descriptors and structural scores are available; descriptor changes have no declared favorable direction.

The highlighted result is metric-specific. The complete tables below include every available specialist workflow and saved revision; distinct protocols have separate leaders.

## Runs included

| Run / evidence record | Mode | Recorded status | Evidence type | Files |
|---|---|---|---|---|
| run_001_specialist_20261130 | specialist | completed | scientific record | [run](../../../../runs/task_007_huj3_gp120_fixed_framework_design/run_001_specialist_20261130/run.json) · [config](../../../../config/tasks/task_007_huj3_gp120_fixed_framework_design/run_001_specialist_20261130.json) · [results](../../../../results/task_007_huj3_gp120_fixed_framework_design/run_001_specialist_20261130/REPORT.md) |
| run_002_antibmpnn_cdr_readiness_specialist_20261124 | specialist | partial | chat: task7_subagent_before_discovery_20261125T050234Z | [run](../../../../runs/task_007_huj3_gp120_fixed_framework_design/run_002_antibmpnn_cdr_readiness_specialist_20261124/run.json) · [config](../../../../config/tasks/task_007_huj3_gp120_fixed_framework_design/run_002_antibmpnn_cdr_readiness_specialist_20261124.json) · [results](../../../../results/task_007_huj3_gp120_fixed_framework_design/run_002_antibmpnn_cdr_readiness_specialist_20261124/REPORT.md) |
| run_003_antibmpnn_boltz2_specialist_20261125 | specialist | partial | chat: task7_subagent | [run](../../../../runs/task_007_huj3_gp120_fixed_framework_design/run_003_antibmpnn_boltz2_specialist_20261125/run.json) · [config](../../../../config/tasks/task_007_huj3_gp120_fixed_framework_design/run_003_antibmpnn_boltz2_specialist_20261125.json) · [results](../../../../results/task_007_huj3_gp120_fixed_framework_design/run_003_antibmpnn_boltz2_specialist_20261125/REPORT.md) |

Reference columns distinguish published literature values from executed native/parent controls. Leaders apply to the stated metric, predictor, construct and sample scope. Score changes are computational results.

## Workflow outcomes

### run_001_specialist_20261130

[Scientific report](../../../../results/task_007_huj3_gp120_fixed_framework_design/run_001_specialist_20261130/scientific_report.md).

Saved shortlist, first five rows (original selection order).

| graph | candidate_id | selection_scope | avg_rank | in_mask_subs | d_pd1 | d_pd2 | d_pd3 |
|---|---|---|---|---|---|---|---|
| G1 | G1_c0002 | S1 | 1.6667 | 4 | 0.02 | -0.12 | 0.0 |
| G1 | G1_c0001 | S1 | 2.0 | 4 | -0.01 | -0.065 | -0.999822 |
| G1 | G1_c0003 | S1 | 3.0 | 4 | -0.19 | -0.17125 | 0.0 |
| G1 | G1_c0004 | S1 | 3.3333 | 4 | -0.04375 | -0.18375 | 0.0 |
| G2 | G2_c0011 | S3 | 3.6667 | 4 | 0.040588 | 0.004706 | -0.997159 |

[Complete shortlist](../../../../results/task_007_huj3_gp120_fixed_framework_design/run_001_specialist_20261130/shortlist.csv).

## Highlighted endpoint

![Specialist computational results](figures/specialist_results.png)

## Complete benchmark tables

Each table preserves its original columns, units, sampling labels and comparison scope. Named revisions are retained as revisions, not additional experiments. Chat-observed tables document saved evidence and do not independently establish who generated it.

<details>
<summary>Table 1: scientific table — 16 rows</summary>


Records: `run_001_specialist_20261130`, `run_003_antibmpnn_boltz2_specialist_20261125`.


[benchmark_comparison.csv](../../../../results/task_007_huj3_gp120_fixed_framework_design/run_001_specialist_20261130/benchmark_comparison.csv). Byte-identical copies are displayed once.


| source | sequence | pd1 | pd2 | pd3 | label |
|---|---|---|---|---|---|
| published_Fig2c_row1 | ARSKSTYLSRDSSGYDY | -0.4271 | +0.3253 | +0.9881 | published top cluster; different sequence, juxtaposition only |
| our_parent_S3 | ARSKSTYISYNSNGYDY | -0.294706 | 0.240588 | 0.985801 | fresh in-batch parent, S3 94-110 |
| our_G1_c0002_G1 | ARSKSTYISYNSNGYDY | -0.294706 | 0.240588 | 0.985801 | shortlist G1; delta vs our parent (0.02,-0.12,0.0) |
| our_G1_c0001_G1 | ARSKSTYISYNSNGYDY | -0.294706 | 0.240588 | 0.985801 | shortlist G1; delta vs our parent (-0.01,-0.065,-0.999822) |
| our_G1_c0003_G1 | ARSKSTYISYNSNGYDY | -0.294706 | 0.240588 | 0.985801 | shortlist G1; delta vs our parent (-0.19,-0.17125,0.0) |
| our_G1_c0004_G1 | ARSKSTYISYNSNGYDY | -0.294706 | 0.240588 | 0.985801 | shortlist G1; delta vs our parent (-0.04375,-0.18375,0.0) |
| our_G2_c0011_G2 | ARSKSTYISWSESGYDY | -0.254118 | 0.245294 | -0.011358 | shortlist G2; delta vs our parent (0.040588,0.004706,-0.997159) |
| our_G2_c0002_G2 | ARSKSTYISTKESGYDY | -0.382941 | 0.322353 | 0.987901 | shortlist G2; delta vs our parent (-0.088235,0.081765,0.0021) |
| our_G2_c0010_G2 | ARSKSTYISWNESGYDY | -0.155294 | 0.269412 | -0.011358 | shortlist G2; delta vs our parent (0.139412,0.028824,-0.997159) |
| our_G2_c0014_G2 | ARSKSTYISWSPSGYDY | -0.337059 | 0.132353 | 0.987935 | shortlist G2; delta vs our parent (-0.042353,-0.108235,0.002133) |
| our_G2_c0006_G2 | ARSKSTYISWEPSGYDY | -0.188824 | 0.185294 | -0.011358 | shortlist G2; delta vs our parent (0.105882,-0.055294,-0.997159) |
| our_G3_c0006_G3 | ARSRSTYLSRDPSGYDY | -0.274118 | 0.27 | 0.988837 | shortlist G3; delta vs our parent (0.020588,0.029412,0.003035) |
| our_G3_c0018_G3 | ARSRSTYLSRSSTGYDY | -0.355294 | 0.274118 | 1.988659 | shortlist G3; delta vs our parent (-0.060588,0.033529,1.002858) |
| our_G3_c0019_G3 | ARSRSTYLSRTSSGYDY | -0.355294 | 0.274118 | 1.988659 | shortlist G3; delta vs our parent (-0.060588,0.033529,1.002858) |
| our_G3_c0015_G3 | ARSRSTYLSRSPSGYDY | -0.358824 | 0.22 | 1.988659 | shortlist G3; delta vs our parent (-0.064118,-0.020588,1.002858) |
| our_G3_c0016_G3 | ARSRSTYLSRSSNGYDY | -0.325294 | 0.304118 | 1.988659 | shortlist G3; delta vs our parent (-0.030588,0.063529,1.002858) |


</details>


[Evaluation guide](../../README.md).
