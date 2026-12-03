# Task 3: Agent Scientist vs antibody specialist — pd1 framework guided cdr design

[Agent Scientist vs reference](agent_scientist_vs_reference.md) · [Antibody specialist vs reference](specialist_vs_reference.md) · [Agent Scientist vs antibody specialist](agent_scientist_vs_specialist.md)

[Published reference and metric definitions](../../../definitions/TASK-003/reference.md).

## Specialist result highlight

**W2_006**: Protenix best ipTM **0.8221** versus matched control 0.6501 0-1 — **26.46% favorable score change**. Protenix candidate versus H965 under the same evaluation stack.

## All scientific runs

| Run / evidence record | Mode | Recorded status | Evidence type | Files |
|---|---|---|---|---|
| run_001_rfantibody_20261114_110401_625a94 | Agent Scientist | completed | scientific record | [config](../../../../config/tasks/TASK-003/run_001_rfantibody_20261114_110401_625a94.json) · [results](../../../../results/TASK-003/run_001_rfantibody_20261114_110401_625a94/REPORT.md) |
| run_002_agcdr_antibmpnn_20261114_110401_625a94 | Agent Scientist | completed | scientific record | [config](../../../../config/tasks/TASK-003/run_002_agcdr_antibmpnn_20261114_110401_625a94.json) · [results](../../../../results/TASK-003/run_002_agcdr_antibmpnn_20261114_110401_625a94/REPORT.md) |
| run_003_prodigy_ipsae_20261114_110401_625a94 | Agent Scientist | completed | scientific record | [config](../../../../config/tasks/TASK-003/run_003_prodigy_ipsae_20261114_110401_625a94.json) · [results](../../../../results/TASK-003/run_003_prodigy_ipsae_20261114_110401_625a94/REPORT.md) |
| run_004_diffab_igdesign_20261123_115029_42680d | Agent Scientist | completed | scientific record | [config](../../../../config/tasks/TASK-003/run_004_diffab_igdesign_20261123_115029_42680d.json) · [results](../../../../results/TASK-003/run_004_diffab_igdesign_20261123_115029_42680d/REPORT.md) |
| run_005_diffab_igdesign_20261123_115029_42680d | specialist | completed | scientific record | [config](../../../../config/tasks/TASK-003/run_005_diffab_igdesign_20261123_115029_42680d.json) · [results](../../../../results/TASK-003/run_005_diffab_igdesign_20261123_115029_42680d/REPORT.md) |

## Linked chat evidence

| Run / evidence record | Mode | Recorded status | Evidence type | Files |
|---|---|---|---|---|
| run_006_rfdiffusion_20261110_130630_cc1e25 | Agent Scientist | partial | chat: task3 | [config](../../../../config/tasks/TASK-003/run_006_rfdiffusion_20261110_130630_cc1e25.json) · [results](../../../../results/TASK-003/run_006_rfdiffusion_20261110_130630_cc1e25/REPORT.md) |
| run_007_agcdr_antibmpnn_20261114_110401_625a94 | Agent Scientist | partial | chat: task3_1 | [config](../../../../config/tasks/TASK-003/run_007_agcdr_antibmpnn_20261114_110401_625a94.json) · [results](../../../../results/TASK-003/run_007_agcdr_antibmpnn_20261114_110401_625a94/REPORT.md) |
| run_008_antibmpnn_igdesign_20261119_164110_1c7d08 | specialist | partial | chat: task3_1_subagent | [config](../../../../config/tasks/TASK-003/run_008_antibmpnn_igdesign_20261119_164110_1c7d08.json) · [results](../../../../results/TASK-003/run_008_antibmpnn_igdesign_20261119_164110_1c7d08/REPORT.md) |
| run_009_protenix_boltz2_20261120_065017_275780 | specialist | partial | chat: task3_1_subagent_v2 | [config](../../../../config/tasks/TASK-003/run_009_protenix_boltz2_20261120_065017_275780.json) · [results](../../../../results/TASK-003/run_009_protenix_boltz2_20261120_065017_275780/REPORT.md) |
| run_010_diffab_igdesign_20261123_115029_42680d | specialist | partial | chat: task3_subagent | [config](../../../../config/tasks/TASK-003/run_010_diffab_igdesign_20261123_115029_42680d.json) · [results](../../../../results/TASK-003/run_010_diffab_igdesign_20261123_115029_42680d/REPORT.md) |

## How to read the comparison

Use the two reference reports above for candidate tables, score direction, matched controls and complete workflow coverage. Agent modes are shown side by side; their differing workflows, budgets and evaluators do not constitute a controlled delegation experiment.

## Detailed workflow comparison

## PD-1 / paired framework — workflow comparison

**PD1T3-019** is the interface-confidence leader and the first-ranked candidate in the saved ipSAE follow-up. It exceeds the matched H965 prediction on both VH/VL ipTM and VH/VL ipSAE. **PD1T3-038** leads candidate predicted energy on both pair records; its VL score is more favorable than H965 and its VH score is less favorable.

### Completed workflows and evaluation lineage

| Run | Role | Calculated output |
| --- | --- | --- |
| run_001_rfantibody_20261114_110401_625a94 | RF-Antibody design + gating | 40 returned; 0 framework/length-eligible |
| run_002_agcdr_antibmpnn_20261114_110401_625a94 | Backbone diversification + AntiBMPNN + Boltz2 | 160 generated; 115 gate-passing; 5 screened + H965 |
| run_003_prodigy_ipsae_20261114_110401_625a94 | Follow-up evaluation of run_002_agcdr_antibmpnn_20261114_110401_625a94 models | 12 Prodigy model records; one ipSAE batch |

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

![Calculated candidate and workflow comparison](https://raw.githubusercontent.com/boltzmannlabs/science-environments/92466771de5cf403bf6d1eea2d39079a06b75dfb/environments/monoclonal_antibody_design/benchmark/evaluation/task_003_pd1_framework_guided_cdr_design/cross_run/figures/results_comparison.png)

**Results chart.** The four panels compare VH/VL ipTM and VH/VL ipSAE with the matched local H965 control. Dashed lines identify the control, while stars highlight PD1T3-019. The follow-up interface scores use the same candidate models as the prediction stage.

![Executed workflow steps](https://raw.githubusercontent.com/boltzmannlabs/science-environments/92466771de5cf403bf6d1eea2d39079a06b75dfb/environments/monoclonal_antibody_design/benchmark/evaluation/task_003_pd1_framework_guided_cdr_design/cross_run/figures/workflow_results.png)

**Workflow diagram.** The diagram separates the RF-Antibody generation/gating route from the backbone-plus-sequence route. It also shows that run_003_prodigy_ipsae_20261114_110401_625a94 is follow-up scoring of run_002_agcdr_antibmpnn_20261114_110401_625a94 models, rather than a separate candidate-generation campaign.

### Saved evidence

[run_001_rfantibody_20261114_110401_625a94: metrics](../../../../results/TASK-003/run_001_rfantibody_20261114_110401_625a94/metrics.csv) · [run_001_rfantibody_20261114_110401_625a94: shortlist](../../../../results/TASK-003/run_001_rfantibody_20261114_110401_625a94/shortlist.csv) · [run_001_rfantibody_20261114_110401_625a94: report](../../../../results/TASK-003/run_001_rfantibody_20261114_110401_625a94/scientific_report.md) · [run_002_agcdr_antibmpnn_20261114_110401_625a94: metrics](../../../../results/TASK-003/run_002_agcdr_antibmpnn_20261114_110401_625a94/metrics.csv) · [run_002_agcdr_antibmpnn_20261114_110401_625a94: shortlist](../../../../results/TASK-003/run_002_agcdr_antibmpnn_20261114_110401_625a94/shortlist.csv) · [run_002_agcdr_antibmpnn_20261114_110401_625a94: report](../../../../results/TASK-003/run_002_agcdr_antibmpnn_20261114_110401_625a94/scientific_report.md) · [run_003_prodigy_ipsae_20261114_110401_625a94: metrics](../../../../results/TASK-003/run_003_prodigy_ipsae_20261114_110401_625a94/metrics.csv) · [run_003_prodigy_ipsae_20261114_110401_625a94: shortlist](../../../../results/TASK-003/run_003_prodigy_ipsae_20261114_110401_625a94/shortlist.csv) · [run_003_prodigy_ipsae_20261114_110401_625a94: report](../../../../results/TASK-003/run_003_prodigy_ipsae_20261114_110401_625a94/scientific_report.md). [Published reference](../../../definitions/TASK-003/reference.md).

### run_004_diffab_igdesign_20261123_115029_42680d — two-arm matched comparison (2026-11-24)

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

![run_004 candidate and arm comparison](https://raw.githubusercontent.com/boltzmannlabs/science-environments/92466771de5cf403bf6d1eea2d39079a06b75dfb/environments/monoclonal_antibody_design/benchmark/evaluation/task_003_pd1_framework_guided_cdr_design/cross_run/figures/results_comparison_run004.png)

**run_004 results chart.** Per-candidate screening-metric distributions by arm (ipTM, epitope-overlap, CDR pLDDT, paratope size) with matched H965 (dashed) and D12 (dotted) controls; stars mark the frozen strict-cap shortlist.

![run_004 executed workflow](https://raw.githubusercontent.com/boltzmannlabs/science-environments/92466771de5cf403bf6d1eea2d39079a06b75dfb/environments/monoclonal_antibody_design/benchmark/evaluation/task_003_pd1_framework_guided_cdr_design/cross_run/figures/workflow_results_run004.png)

**run_004 workflow diagram.** Frozen stage-0 inputs feed the two design arms; shared gates pool 48 records into screening, sequence metrics and the pre-registered frozen selection, followed by refinement, Boltz-2 concordance and the label-guarded bundle.

Evidence: [run_004 report](../../../../results/TASK-003/run_004_diffab_igdesign_20261123_115029_42680d/scientific_report.md) · [run_004 metrics](../../../../results/TASK-003/run_004_diffab_igdesign_20261123_115029_42680d/metrics.csv) · [run_004 bundle benchmark rows](../../../../results/TASK-003/run_004_diffab_igdesign_20261123_115029_42680d/benchmark_comparison.csv).

[Evaluation guide](../../README.md).
