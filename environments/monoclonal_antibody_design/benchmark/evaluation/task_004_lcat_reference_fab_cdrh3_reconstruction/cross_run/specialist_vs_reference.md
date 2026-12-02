# Task 4: Antibody specialist vs reference — lcat reference fab cdrh3 reconstruction

Task **4** · 5 Agent Scientist and 4 specialist scientific records · 5 linked chat records. Repeated tables and chat views retain their identities and are not counted as independent experiments.

[Published reference and metric definitions](../../../definitions/task_004_lcat_reference_fab_cdrh3_reconstruction/reference.md).

[Agent Scientist vs reference](agent_scientist_vs_reference.md) · [Antibody specialist vs reference](specialist_vs_reference.md) · [Agent Scientist vs antibody specialist](agent_scientist_vs_specialist.md)

## Best verified specialist results

LCAT sequence recovery: mean H3 AAR 0.2665; maximum 0.3158. No geometry-eligible full-atom candidates in the recovery panel.

The highlighted result is metric-specific. The complete tables below include every available specialist workflow and saved revision; distinct protocols have separate leaders.

## Runs included

| Run / evidence record | Mode | Recorded status | Evidence type | Files |
|---|---|---|---|---|
| run_006_agcdr_diff_gap_input_h3 | specialist | partial | scientific record | [run](../../../../runs/task_004_lcat_reference_fab_cdrh3_reconstruction/run_006_agcdr_diff_gap_input_h3/run.json) · [config](../../../../config/tasks/task_004_lcat_reference_fab_cdrh3_reconstruction/run_006_agcdr_diff_gap_input_h3.json) · [results](../../../../results/task_004_lcat_reference_fab_cdrh3_reconstruction/run_006_agcdr_diff_gap_input_h3/REPORT.md) |
| run_007_abflow_csp_ddg_selection_h3 | specialist | partial | scientific record | [run](../../../../runs/task_004_lcat_reference_fab_cdrh3_reconstruction/run_007_abflow_csp_ddg_selection_h3/run.json) · [config](../../../../config/tasks/task_004_lcat_reference_fab_cdrh3_reconstruction/run_007_abflow_csp_ddg_selection_h3.json) · [results](../../../../results/task_004_lcat_reference_fab_cdrh3_reconstruction/run_007_abflow_csp_ddg_selection_h3/REPORT.md) |
| run_008_benchmark_recovery_fullatom | specialist | partial | scientific record | [run](../../../../runs/task_004_lcat_reference_fab_cdrh3_reconstruction/run_008_benchmark_recovery_fullatom/run.json) · [config](../../../../config/tasks/task_004_lcat_reference_fab_cdrh3_reconstruction/run_008_benchmark_recovery_fullatom.json) · [results](../../../../results/task_004_lcat_reference_fab_cdrh3_reconstruction/run_008_benchmark_recovery_fullatom/REPORT.md) |
| run_010_specialist_20261130 | specialist | partial | scientific record | [run](../../../../runs/task_004_lcat_reference_fab_cdrh3_reconstruction/run_010_specialist_20261130/run.json) · [config](../../../../config/tasks/task_004_lcat_reference_fab_cdrh3_reconstruction/run_010_specialist_20261130.json) · [results](../../../../results/task_004_lcat_reference_fab_cdrh3_reconstruction/run_010_specialist_20261130/REPORT.md) |
| run_013_abflow_antibmpnn_screening_specialist_20261119 | specialist | partial | chat: task4_1_subagent | [run](../../../../runs/task_004_lcat_reference_fab_cdrh3_reconstruction/run_013_abflow_antibmpnn_screening_specialist_20261119/run.json) · [config](../../../../config/tasks/task_004_lcat_reference_fab_cdrh3_reconstruction/run_013_abflow_antibmpnn_screening_specialist_20261119.json) · [results](../../../../results/task_004_lcat_reference_fab_cdrh3_reconstruction/run_013_abflow_antibmpnn_screening_specialist_20261119/REPORT.md) |
| run_014_antibody_tool_readiness_specialist_20261120 | specialist | partial | chat: task4_1_subagent_v2 | [run](../../../../runs/task_004_lcat_reference_fab_cdrh3_reconstruction/run_014_antibody_tool_readiness_specialist_20261120/run.json) · [config](../../../../config/tasks/task_004_lcat_reference_fab_cdrh3_reconstruction/run_014_antibody_tool_readiness_specialist_20261120.json) · [results](../../../../results/task_004_lcat_reference_fab_cdrh3_reconstruction/run_014_antibody_tool_readiness_specialist_20261120/REPORT.md) |
| run_015_abflow_fullatom_validation_specialist_20261123 | specialist | partial | chat: task4_subagent | [run](../../../../runs/task_004_lcat_reference_fab_cdrh3_reconstruction/run_015_abflow_fullatom_validation_specialist_20261123/run.json) · [config](../../../../config/tasks/task_004_lcat_reference_fab_cdrh3_reconstruction/run_015_abflow_fullatom_validation_specialist_20261123.json) · [results](../../../../results/task_004_lcat_reference_fab_cdrh3_reconstruction/run_015_abflow_fullatom_validation_specialist_20261123/REPORT.md) |

Reference columns distinguish published literature values from executed native/parent controls. Leaders apply to the stated metric, predictor, construct and sample scope. Score changes are computational results.

## Candidate results and reference comparison

### Continuation 2026-11-24 (epitope_abgen excluded by user)

| Run | Conditioning | Outcome |
| --- | --- | --- |
| run_006_agcdr_diff_gap_input_h3 | AgCDR-Diff on H3-gapped masked input (job 6b056214...) | **Negative**: service renumbered gapped VH contiguously, discarded the gap; no H3 generated; sequences passthrough (8 samples retained) |
| run_007_abflow_csp_ddg_selection_h3 (route b) | CSP single fold of non-native GLY bridge (ckpt e079d3cf, no pep file) + AntiBMPNN window realization (job 6b059ec9) | 32 candidates (20 unique H3): AAR mean 0.2665 max 0.3158; CAAR@6.6A 0.1667; structural endpoints at fold level (TM 0.109, lDDT-bb 0.667, EP3a 54.4/EP3b 41.7/EP3c 26.0 A) — whole-Fv refold disclosed; EP6/EP7 unavailable-by-construction; single-fold diversity caveat |

Prior-run values (run_001-004) remain as recorded above; wf2_diffab historical pool disclosed as native-H3-backbone-conditioned (ineligible for reuse). Single-case numbers vs 60-case aggregates are context bands only; no reproduction claim. Fab1 identity correction applies throughout.

## Workflow outcomes

### run_006_agcdr_diff_gap_input_h3

[Scientific report](../../../../results/task_004_lcat_reference_fab_cdrh3_reconstruction/run_006_agcdr_diff_gap_input_h3/scientific_report.md).

No saved benchmark table; use the recorded status and linked evidence for this workflow.

### run_007_abflow_csp_ddg_selection_h3

[Scientific report](../../../../results/task_004_lcat_reference_fab_cdrh3_reconstruction/run_007_abflow_csp_ddg_selection_h3/scientific_report.md).

Saved shortlist, first five rows (original selection order).

| rank | candidate_id | sample | antiBMPNN_score | eligible | identity_to_native | notes |
|---|---|---|---|---|---|---|
| 1 | csp_h3_001 | 1 | 0.6717 | eligible | False | frozen pre-unseal; ranking=AntiBMPNN sample order |
| 2 | csp_h3_002 | 2 | 0.7197 | eligible | False | frozen pre-unseal; ranking=AntiBMPNN sample order |
| 3 | csp_h3_003 | 3 | 0.7388 | eligible | False | frozen pre-unseal; ranking=AntiBMPNN sample order |
| 4 | csp_h3_004 | 4 | 0.7637 | eligible | False | frozen pre-unseal; ranking=AntiBMPNN sample order |
| 5 | csp_h3_005 | 5 | 0.7414 | eligible | False | frozen pre-unseal; ranking=AntiBMPNN sample order |

[Complete shortlist](../../../../results/task_004_lcat_reference_fab_cdrh3_reconstruction/run_007_abflow_csp_ddg_selection_h3/shortlist.csv).

### run_008_benchmark_recovery_fullatom

[Scientific report](../../../../results/task_004_lcat_reference_fab_cdrh3_reconstruction/run_008_benchmark_recovery_fullatom/report_recovery.md).

### run_010_specialist_20261130

[Scientific report](../../../../results/task_004_lcat_reference_fab_cdrh3_reconstruction/run_010_specialist_20261130/scientific_report.md).

## Highlighted endpoint

![Specialist computational results](figures/specialist_results.png)

## Complete benchmark tables

Each table preserves its original columns, units, sampling labels and comparison scope. Named revisions are retained as revisions, not additional experiments. Chat-observed tables document saved evidence and do not independently establish who generated it.

<details>
<summary>Table 1: scientific table — 8 rows</summary>


Records: `run_007_abflow_csp_ddg_selection_h3`, `run_015_abflow_fullatom_validation_specialist_20261123`.


[benchmark_comparison.csv](../../../../results/task_004_lcat_reference_fab_cdrh3_reconstruction/run_007_abflow_csp_ddg_selection_h3/benchmark_comparison.csv). Byte-identical copies are displayed once.


| metric | published_60case_mean | published_SD | this_run_5BV7 | direction | comparison_note |
|---|---|---|---|---|---|
| AAR | 0.4234 | 0.1334 | 0.2665 | higher | single-case context band only; no reproduction claim; Table1/Table2 scopes separate |
| CAAR | 0.2824 | 0.2037 | 0.1667 | higher | single-case context band only; no reproduction claim; Table1/Table2 scopes separate |
| TM-score | 0.9736 | 0.009 | 0.1090291885008689 | higher | single-case context band only; no reproduction claim; Table1/Table2 scopes separate |
| lDDT | 0.8522 | 0.0216 | 0.666843539219788 | higher | single-case context band only; no reproduction claim; Table1/Table2 scopes separate |
| RMSD-a (released-evaluator variant) | 8.25 | 4.55 | 54.41148627000221 | lower; def-ambiguous band | single-case context band only; no reproduction claim; Table1/Table2 scopes separate |
| RMSD-b (Sec5.2 variant) |  |  | 41.73823695372685 | lower; labeled variant | single-case context band only; no reproduction claim; Table1/Table2 scopes separate |
| RMSD-c (AppC variant) |  |  | 26.004287330725823 | lower; labeled variant | single-case context band only; no reproduction claim; Table1/Table2 scopes separate |
| DockQ | 0.423 | 0.161 | unavailable-by-construction | higher | single-case context band only; no reproduction claim; Table1/Table2 scopes separate |


</details>

<details>
<summary>Table 2: scientific table — 7 rows</summary>


Records: `run_008_benchmark_recovery_fullatom`.


[benchmark_comparison_recovery.csv](../../../../results/task_004_lcat_reference_fab_cdrh3_reconstruction/run_008_benchmark_recovery_fullatom/benchmark_comparison_recovery.csv). Byte-identical copies are displayed once.


| metric | published_60case_mean | published_SD | this_recovery_5BV7 | direction | note |
|---|---|---|---|---|---|
| AAR | 0.4234 | 0.1334 | 0.2665 | higher | single-case context bands; no reproduction claim; source-reported vs computed vs unavailable vs not-applicable kept separate |
| CAAR | 0.2824 | 0.2037 | 0.1667 | higher | single-case context bands; no reproduction claim; source-reported vs computed vs unavailable vs not-applicable kept separate |
| TM-score (candidate-specific) | 0.9736 | 0.009 | UNAVAILABLE (invalid structures) | higher | single-case context bands; no reproduction claim; source-reported vs computed vs unavailable vs not-applicable kept separate |
| lDDT-allatom (candidate-specific) | 0.8522 | 0.0216 | UNAVAILABLE (invalid structures) | higher | single-case context bands; no reproduction claim; source-reported vs computed vs unavailable vs not-applicable kept separate |
| RMSD Table1 (def-ambiguous) | 8.25 | 4.55 | UNAVAILABLE (invalid structures) | lower | single-case context bands; no reproduction claim; source-reported vs computed vs unavailable vs not-applicable kept separate |
| DockQ v1 | 0.423 | 0.161 | UNAVAILABLE (invalid structures; v2 not installed) | higher | single-case context bands; no reproduction claim; source-reported vs computed vs unavailable vs not-applicable kept separate |
| contacts/clashes | n/a | n/a | UNAVAILABLE (invalid structures) | per 6.6/2.0 A frozen | single-case context bands; no reproduction claim; source-reported vs computed vs unavailable vs not-applicable kept separate |


</details>

<details>
<summary>Table 3: scientific table — 7 rows</summary>


Records: `run_010_specialist_20261130`, `run_015_abflow_fullatom_validation_specialist_20261123`.


[benchmark_comparison.csv](../../../../results/task_004_lcat_reference_fab_cdrh3_reconstruction/run_010_specialist_20261130/benchmark_comparison.csv). Byte-identical copies are displayed once.


| metric | published_60case_mean | published_SD | this_recovery_5BV7 | direction | note |
|---|---|---|---|---|---|
| AAR | 0.4234 | 0.1334 | 0.2665 | higher | single-case context bands; no reproduction claim; source-reported vs computed vs unavailable vs not-applicable kept separate |
| CAAR | 0.2824 | 0.2037 | 0.1667 | higher | single-case context bands; no reproduction claim; source-reported vs computed vs unavailable vs not-applicable kept separate |
| TM-score (candidate-specific) | 0.9736 | 0.009 | UNAVAILABLE (invalid structures) | higher | single-case context bands; no reproduction claim; source-reported vs computed vs unavailable vs not-applicable kept separate |
| lDDT-allatom (candidate-specific) | 0.8522 | 0.0216 | UNAVAILABLE (invalid structures) | higher | single-case context bands; no reproduction claim; source-reported vs computed vs unavailable vs not-applicable kept separate |
| RMSD Table1 (def-ambiguous) | 8.25 | 4.55 | UNAVAILABLE (invalid structures) | lower | single-case context bands; no reproduction claim; source-reported vs computed vs unavailable vs not-applicable kept separate |
| DockQ v1 | 0.423 | 0.161 | UNAVAILABLE (invalid structures; v2 not installed) | higher | single-case context bands; no reproduction claim; source-reported vs computed vs unavailable vs not-applicable kept separate |
| contacts/clashes | n/a | n/a | UNAVAILABLE (invalid structures) | per 6.6/2.0 A frozen | single-case context bands; no reproduction claim; source-reported vs computed vs unavailable vs not-applicable kept separate |


</details>

<details>
<summary>Table 4: chat-observed table — 225 rows</summary>


Records: `run_013_abflow_antibmpnn_screening_specialist_20261119`, `run_014_antibody_tool_readiness_specialist_20261120`.


[benchmark_comparison.csv](../../../../results/task_004_lcat_reference_fab_cdrh3_reconstruction/run_013_abflow_antibmpnn_screening_specialist_20261119/artifacts/lcat_results/benchmark_comparison.csv). Byte-identical copies are displayed once.


| section | lane | track | level | metric | stat | value | sd | n | direction | units | provenance | comparability |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| our_single_case | wf1_abflow | h3_only | raw | AAR | mean | 0.5263 |  | 33 | higher |  | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | h3_only | raw | AAR | median | 0.5263 |  | 33 | higher |  | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | h3_only | raw | AAR | best | 0.5263 |  | 33 | higher |  | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | h3_only | raw | CAAR | mean | 0.2857 |  | 33 | higher |  | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | h3_only | raw | CAAR | median | 0.2857 |  | 33 | higher |  | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | h3_only | raw | CAAR | best | 0.2857 |  | 33 | higher |  | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | h3_only | raw | TM-score chain C (raw sum) | mean | 119.3909 |  | 33 | higher |  | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | h3_only | raw | TM-score chain C (raw sum) | median | 119.4033 |  | 33 | higher |  | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | h3_only | raw | TM-score chain C (raw sum) | best | 119.6091 |  | 33 | higher |  | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | h3_only | raw | TM-score Fab B+C (raw sum) | mean | 226.8003 |  | 33 | higher |  | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | h3_only | raw | TM-score Fab B+C (raw sum) | median | 226.8094 |  | 33 | higher |  | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | h3_only | raw | TM-score Fab B+C (raw sum) | best | 226.9537 |  | 33 | higher |  | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | h3_only | raw | lDDT window | mean | 0.5370 |  | 33 | higher |  | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | h3_only | raw | lDDT window | median | 0.5361 |  | 33 | higher |  | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | h3_only | raw | lDDT window | best | 0.5508 |  | 33 | higher |  | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | h3_only | raw | lDDT Fab | mean | 0.8227 |  | 33 | higher |  | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | h3_only | raw | lDDT Fab | median | 0.8227 |  | 33 | higher |  | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | h3_only | raw | lDDT Fab | best | 0.8237 |  | 33 | higher |  | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | h3_only | raw | DockQ | mean | not_computable |  | 33 | higher |  | this_run | single case; definition in metrics.json#definitions |
| our_single_case | wf1_abflow | h3_only | raw | RMSD global no-refit (backbone, A) | mean | 2.9313 |  | 33 | lower | A | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | h3_only | raw | RMSD global no-refit (backbone, A) | median | 2.9262 |  | 33 | lower | A | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | h3_only | raw | RMSD global no-refit (backbone, A) | best | 2.8300 |  | 33 | lower | A | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | h3_only | raw | RMSD global no-refit (CA, A) | mean | 2.6321 |  | 33 | lower | A | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | h3_only | raw | RMSD global no-refit (CA, A) | median | 2.6240 |  | 33 | lower | A | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | h3_only | raw | RMSD global no-refit (CA, A) | best | 2.5263 |  | 33 | lower | A | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | h3_only | raw | RMSD local window (backbone, A) | mean | 1.9789 |  | 33 | lower | A | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | h3_only | raw | RMSD local window (backbone, A) | median | 1.9711 |  | 33 | lower | A | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | h3_only | raw | RMSD local window (backbone, A) | best | 1.9312 |  | 33 | lower | A | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | h3_only | raw | RMSD local window (CA, A) | mean | 1.9878 |  | 33 | lower | A | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | h3_only | raw | RMSD local window (CA, A) | median | 1.9793 |  | 33 | lower | A | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | h3_only | raw | RMSD local window (CA, A) | best | 1.9380 |  | 33 | lower | A | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | h3_only | raw | TM-score chain C (derived normalized) | mean | 0.9475 |  | 33 | lower |  | this_run | single case; DERIVED normalized (raw_sum / native L_norm); not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | h3_only | raw | TM-score chain C (derived normalized) | median | 0.9476 |  | 33 | lower |  | this_run | single case; DERIVED normalized (raw_sum / native L_norm); not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | h3_only | raw | TM-score chain C (derived normalized) | best | 0.9493 |  | 33 | lower |  | this_run | single case; DERIVED normalized (raw_sum / native L_norm); not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | h3_only | raw | TM-score Fab B+C (derived normalized) | mean | 0.9651 |  | 33 | lower |  | this_run | single case; DERIVED normalized (raw_sum / native L_norm); not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | h3_only | raw | TM-score Fab B+C (derived normalized) | median | 0.9651 |  | 33 | lower |  | this_run | single case; DERIVED normalized (raw_sum / native L_norm); not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | h3_only | raw | TM-score Fab B+C (derived normalized) | best | 0.9658 |  | 33 | lower |  | this_run | single case; DERIVED normalized (raw_sum / native L_norm); not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | h3_only | unique | AAR | mean | 0.5263 |  | 4 | higher |  | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | h3_only | unique | AAR | median | 0.5263 |  | 4 | higher |  | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | h3_only | unique | AAR | best | 0.5263 |  | 4 | higher |  | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | h3_only | unique | CAAR | mean | 0.2857 |  | 4 | higher |  | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | h3_only | unique | CAAR | median | 0.2857 |  | 4 | higher |  | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | h3_only | unique | CAAR | best | 0.2857 |  | 4 | higher |  | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | h3_only | unique | TM-score chain C (raw sum) | mean | 119.3263 |  | 4 | higher |  | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | h3_only | unique | TM-score chain C (raw sum) | median | 119.3366 |  | 4 | higher |  | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | h3_only | unique | TM-score chain C (raw sum) | best | 119.4373 |  | 4 | higher |  | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | h3_only | unique | TM-score Fab B+C (raw sum) | mean | 226.7618 |  | 4 | higher |  | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | h3_only | unique | TM-score Fab B+C (raw sum) | median | 226.7702 |  | 4 | higher |  | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | h3_only | unique | TM-score Fab B+C (raw sum) | best | 226.8189 |  | 4 | higher |  | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | h3_only | unique | lDDT window | mean | 0.5377 |  | 4 | higher |  | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | h3_only | unique | lDDT window | median | 0.5341 |  | 4 | higher |  | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | h3_only | unique | lDDT window | best | 0.5508 |  | 4 | higher |  | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | h3_only | unique | lDDT Fab | mean | 0.8228 |  | 4 | higher |  | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | h3_only | unique | lDDT Fab | median | 0.8229 |  | 4 | higher |  | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | h3_only | unique | lDDT Fab | best | 0.8233 |  | 4 | higher |  | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | h3_only | unique | DockQ | mean | not_computable |  | 4 | higher |  | this_run | single case; definition in metrics.json#definitions |
| our_single_case | wf1_abflow | h3_only | unique | RMSD global no-refit (backbone, A) | mean | 2.9430 |  | 4 | lower | A | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | h3_only | unique | RMSD global no-refit (backbone, A) | median | 2.9456 |  | 4 | lower | A | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | h3_only | unique | RMSD global no-refit (backbone, A) | best | 2.8981 |  | 4 | lower | A | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | h3_only | unique | RMSD global no-refit (CA, A) | mean | 2.6512 |  | 4 | lower | A | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | h3_only | unique | RMSD global no-refit (CA, A) | median | 2.6449 |  | 4 | lower | A | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | h3_only | unique | RMSD global no-refit (CA, A) | best | 2.6066 |  | 4 | lower | A | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | h3_only | unique | RMSD local window (backbone, A) | mean | 1.9927 |  | 4 | lower | A | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | h3_only | unique | RMSD local window (backbone, A) | median | 1.9982 |  | 4 | lower | A | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | h3_only | unique | RMSD local window (backbone, A) | best | 1.9389 |  | 4 | lower | A | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | h3_only | unique | RMSD local window (CA, A) | mean | 2.0004 |  | 4 | lower | A | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | h3_only | unique | RMSD local window (CA, A) | median | 1.9996 |  | 4 | lower | A | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | h3_only | unique | RMSD local window (CA, A) | best | 1.9606 |  | 4 | lower | A | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | h3_only | unique | TM-score chain C (derived normalized) | mean | 0.9470 |  | 4 | lower |  | this_run | single case; DERIVED normalized (raw_sum / native L_norm); not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | h3_only | unique | TM-score chain C (derived normalized) | median | 0.9471 |  | 4 | lower |  | this_run | single case; DERIVED normalized (raw_sum / native L_norm); not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | h3_only | unique | TM-score chain C (derived normalized) | best | 0.9479 |  | 4 | lower |  | this_run | single case; DERIVED normalized (raw_sum / native L_norm); not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | h3_only | unique | TM-score Fab B+C (derived normalized) | mean | 0.9649 |  | 4 | lower |  | this_run | single case; DERIVED normalized (raw_sum / native L_norm); not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | h3_only | unique | TM-score Fab B+C (derived normalized) | median | 0.9650 |  | 4 | lower |  | this_run | single case; DERIVED normalized (raw_sum / native L_norm); not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | h3_only | unique | TM-score Fab B+C (derived normalized) | best | 0.9652 |  | 4 | lower |  | this_run | single case; DERIVED normalized (raw_sum / native L_norm); not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | multi_cdr | raw | AAR | mean | 0.4211 |  | 1 | higher |  | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | multi_cdr | raw | AAR | median | 0.4211 |  | 1 | higher |  | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | multi_cdr | raw | AAR | best | 0.4211 |  | 1 | higher |  | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | multi_cdr | raw | CAAR | mean | 0.1429 |  | 1 | higher |  | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | multi_cdr | raw | CAAR | median | 0.1429 |  | 1 | higher |  | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | multi_cdr | raw | CAAR | best | 0.1429 |  | 1 | higher |  | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | multi_cdr | raw | TM-score chain C (raw sum) | mean | 118.5964 |  | 1 | higher |  | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | multi_cdr | raw | TM-score chain C (raw sum) | median | 118.5964 |  | 1 | higher |  | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | multi_cdr | raw | TM-score chain C (raw sum) | best | 118.5964 |  | 1 | higher |  | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | multi_cdr | raw | TM-score Fab B+C (raw sum) | mean | 225.4200 |  | 1 | higher |  | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | multi_cdr | raw | TM-score Fab B+C (raw sum) | median | 225.4200 |  | 1 | higher |  | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | multi_cdr | raw | TM-score Fab B+C (raw sum) | best | 225.4200 |  | 1 | higher |  | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | multi_cdr | raw | lDDT window | mean | 0.4528 |  | 1 | higher |  | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | multi_cdr | raw | lDDT window | median | 0.4528 |  | 1 | higher |  | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | multi_cdr | raw | lDDT window | best | 0.4528 |  | 1 | higher |  | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | multi_cdr | raw | lDDT Fab | mean | 0.8167 |  | 1 | higher |  | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | multi_cdr | raw | lDDT Fab | median | 0.8167 |  | 1 | higher |  | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | multi_cdr | raw | lDDT Fab | best | 0.8167 |  | 1 | higher |  | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | multi_cdr | raw | DockQ | mean | not_computable |  | 1 | higher |  | this_run | single case; definition in metrics.json#definitions |
| our_single_case | wf1_abflow | multi_cdr | raw | RMSD global no-refit (backbone, A) | mean | 2.6675 |  | 1 | lower | A | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | multi_cdr | raw | RMSD global no-refit (backbone, A) | median | 2.6675 |  | 1 | lower | A | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | multi_cdr | raw | RMSD global no-refit (backbone, A) | best | 2.6675 |  | 1 | lower | A | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | multi_cdr | raw | RMSD global no-refit (CA, A) | mean | 2.6668 |  | 1 | lower | A | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | multi_cdr | raw | RMSD global no-refit (CA, A) | median | 2.6668 |  | 1 | lower | A | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | multi_cdr | raw | RMSD global no-refit (CA, A) | best | 2.6668 |  | 1 | lower | A | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | multi_cdr | raw | RMSD local window (backbone, A) | mean | 2.6244 |  | 1 | lower | A | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | multi_cdr | raw | RMSD local window (backbone, A) | median | 2.6244 |  | 1 | lower | A | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | multi_cdr | raw | RMSD local window (backbone, A) | best | 2.6244 |  | 1 | lower | A | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | multi_cdr | raw | RMSD local window (CA, A) | mean | 2.6302 |  | 1 | lower | A | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | multi_cdr | raw | RMSD local window (CA, A) | median | 2.6302 |  | 1 | lower | A | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | multi_cdr | raw | RMSD local window (CA, A) | best | 2.6302 |  | 1 | lower | A | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | multi_cdr | raw | TM-score chain C (derived normalized) | mean | 0.9412 |  | 1 | lower |  | this_run | single case; DERIVED normalized (raw_sum / native L_norm); not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | multi_cdr | raw | TM-score chain C (derived normalized) | median | 0.9412 |  | 1 | lower |  | this_run | single case; DERIVED normalized (raw_sum / native L_norm); not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | multi_cdr | raw | TM-score chain C (derived normalized) | best | 0.9412 |  | 1 | lower |  | this_run | single case; DERIVED normalized (raw_sum / native L_norm); not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | multi_cdr | raw | TM-score Fab B+C (derived normalized) | mean | 0.9592 |  | 1 | lower |  | this_run | single case; DERIVED normalized (raw_sum / native L_norm); not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | multi_cdr | raw | TM-score Fab B+C (derived normalized) | median | 0.9592 |  | 1 | lower |  | this_run | single case; DERIVED normalized (raw_sum / native L_norm); not comparable to 60-case aggregate means |
| our_single_case | wf1_abflow | multi_cdr | raw | TM-score Fab B+C (derived normalized) | best | 0.9592 |  | 1 | lower |  | this_run | single case; DERIVED normalized (raw_sum / native L_norm); not comparable to 60-case aggregate means |
| our_single_case | wf2_diffab | h3_only | raw | AAR | mean | 0.2928 |  | 16 | higher |  | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf2_diffab | h3_only | raw | AAR | median | 0.3158 |  | 16 | higher |  | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf2_diffab | h3_only | raw | AAR | best | 0.3684 |  | 16 | higher |  | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf2_diffab | h3_only | raw | CAAR | mean | 0.1250 |  | 16 | higher |  | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf2_diffab | h3_only | raw | CAAR | median | 0.1429 |  | 16 | higher |  | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf2_diffab | h3_only | raw | CAAR | best | 0.4286 |  | 16 | higher |  | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf2_diffab | h3_only | raw | TM-score chain C (raw sum) | mean | 118.0518 |  | 16 | higher |  | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf2_diffab | h3_only | raw | TM-score chain C (raw sum) | median | 118.1447 |  | 16 | higher |  | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf2_diffab | h3_only | raw | TM-score chain C (raw sum) | best | 120.0581 |  | 16 | higher |  | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf2_diffab | h3_only | raw | TM-score Fab B+C (raw sum) | mean | 225.6196 |  | 16 | higher |  | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf2_diffab | h3_only | raw | TM-score Fab B+C (raw sum) | median | 225.7358 |  | 16 | higher |  | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf2_diffab | h3_only | raw | TM-score Fab B+C (raw sum) | best | 227.7011 |  | 16 | higher |  | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf2_diffab | h3_only | raw | lDDT window | mean | 0.6641 |  | 16 | higher |  | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf2_diffab | h3_only | raw | lDDT window | median | 0.6587 |  | 16 | higher |  | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf2_diffab | h3_only | raw | lDDT window | best | 0.7226 |  | 16 | higher |  | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf2_diffab | h3_only | raw | lDDT Fab | mean | 0.9761 |  | 16 | higher |  | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf2_diffab | h3_only | raw | lDDT Fab | median | 0.9757 |  | 16 | higher |  | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf2_diffab | h3_only | raw | lDDT Fab | best | 0.9800 |  | 16 | higher |  | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf2_diffab | h3_only | raw | DockQ | mean | 0.0002 |  | 16 | higher |  | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf2_diffab | h3_only | raw | DockQ | median | 0.0002 |  | 16 | higher |  | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf2_diffab | h3_only | raw | DockQ | best | 0.0002 |  | 16 | higher |  | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf2_diffab | h3_only | raw | RMSD global no-refit (backbone, A) | mean | 4.1001 |  | 16 | lower | A | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf2_diffab | h3_only | raw | RMSD global no-refit (backbone, A) | median | 4.1450 |  | 16 | lower | A | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf2_diffab | h3_only | raw | RMSD global no-refit (backbone, A) | best | 2.7307 |  | 16 | lower | A | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf2_diffab | h3_only | raw | RMSD global no-refit (CA, A) | mean | 4.1277 |  | 16 | lower | A | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf2_diffab | h3_only | raw | RMSD global no-refit (CA, A) | median | 4.1507 |  | 16 | lower | A | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf2_diffab | h3_only | raw | RMSD global no-refit (CA, A) | best | 2.7757 |  | 16 | lower | A | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf2_diffab | h3_only | raw | RMSD local window (backbone, A) | mean | 2.7165 |  | 16 | lower | A | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf2_diffab | h3_only | raw | RMSD local window (backbone, A) | median | 2.6915 |  | 16 | lower | A | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf2_diffab | h3_only | raw | RMSD local window (backbone, A) | best | 2.1404 |  | 16 | lower | A | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf2_diffab | h3_only | raw | RMSD local window (CA, A) | mean | 2.7936 |  | 16 | lower | A | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf2_diffab | h3_only | raw | RMSD local window (CA, A) | median | 2.8438 |  | 16 | lower | A | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf2_diffab | h3_only | raw | RMSD local window (CA, A) | best | 2.1963 |  | 16 | lower | A | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf2_diffab | h3_only | raw | TM-score chain C (derived normalized) | mean | 0.9369 |  | 16 | lower |  | this_run | single case; DERIVED normalized (raw_sum / native L_norm); not comparable to 60-case aggregate means |
| our_single_case | wf2_diffab | h3_only | raw | TM-score chain C (derived normalized) | median | 0.9377 |  | 16 | lower |  | this_run | single case; DERIVED normalized (raw_sum / native L_norm); not comparable to 60-case aggregate means |
| our_single_case | wf2_diffab | h3_only | raw | TM-score chain C (derived normalized) | best | 0.9528 |  | 16 | lower |  | this_run | single case; DERIVED normalized (raw_sum / native L_norm); not comparable to 60-case aggregate means |
| our_single_case | wf2_diffab | h3_only | raw | TM-score Fab B+C (derived normalized) | mean | 0.9601 |  | 16 | lower |  | this_run | single case; DERIVED normalized (raw_sum / native L_norm); not comparable to 60-case aggregate means |
| our_single_case | wf2_diffab | h3_only | raw | TM-score Fab B+C (derived normalized) | median | 0.9606 |  | 16 | lower |  | this_run | single case; DERIVED normalized (raw_sum / native L_norm); not comparable to 60-case aggregate means |
| our_single_case | wf2_diffab | h3_only | raw | TM-score Fab B+C (derived normalized) | best | 0.9689 |  | 16 | lower |  | this_run | single case; DERIVED normalized (raw_sum / native L_norm); not comparable to 60-case aggregate means |
| our_single_case | wf2_diffab | h3_only | eligible-only (n=15) | AAR | mean | 0.2947 |  | 15 | higher |  | this_run | wf2 eligible-only n=15 (excludes ineligible H3_0011); single case; not comparable to 60-case aggregate means |
| our_single_case | wf2_diffab | h3_only | eligible-only (n=15) | AAR | median | 0.3158 |  | 15 | higher |  | this_run | wf2 eligible-only n=15 (excludes ineligible H3_0011); single case; not comparable to 60-case aggregate means |
| our_single_case | wf2_diffab | h3_only | eligible-only (n=15) | AAR | best | 0.3684 |  | 15 | higher |  | this_run | wf2 eligible-only n=15 (excludes ineligible H3_0011); single case; not comparable to 60-case aggregate means |
| our_single_case | wf2_diffab | h3_only | eligible-only (n=15) | CAAR | mean | 0.1238 |  | 15 | higher |  | this_run | wf2 eligible-only n=15 (excludes ineligible H3_0011); single case; not comparable to 60-case aggregate means |
| our_single_case | wf2_diffab | h3_only | eligible-only (n=15) | CAAR | median | 0.1429 |  | 15 | higher |  | this_run | wf2 eligible-only n=15 (excludes ineligible H3_0011); single case; not comparable to 60-case aggregate means |
| our_single_case | wf2_diffab | h3_only | eligible-only (n=15) | CAAR | best | 0.4286 |  | 15 | higher |  | this_run | wf2 eligible-only n=15 (excludes ineligible H3_0011); single case; not comparable to 60-case aggregate means |
| our_single_case | wf2_diffab | h3_only | eligible-only (n=15) | TM-score chain C (raw sum) | mean | 117.9485 |  | 15 | higher |  | this_run | wf2 eligible-only n=15 (excludes ineligible H3_0011); single case; not comparable to 60-case aggregate means |
| our_single_case | wf2_diffab | h3_only | eligible-only (n=15) | TM-score chain C (raw sum) | median | 118.0410 |  | 15 | higher |  | this_run | wf2 eligible-only n=15 (excludes ineligible H3_0011); single case; not comparable to 60-case aggregate means |
| our_single_case | wf2_diffab | h3_only | eligible-only (n=15) | TM-score chain C (raw sum) | best | 120.0581 |  | 15 | higher |  | this_run | wf2 eligible-only n=15 (excludes ineligible H3_0011); single case; not comparable to 60-case aggregate means |
| our_single_case | wf2_diffab | h3_only | eligible-only (n=15) | TM-score Fab B+C (raw sum) | mean | 225.5172 |  | 15 | higher |  | this_run | wf2 eligible-only n=15 (excludes ineligible H3_0011); single case; not comparable to 60-case aggregate means |
| our_single_case | wf2_diffab | h3_only | eligible-only (n=15) | TM-score Fab B+C (raw sum) | median | 225.7131 |  | 15 | higher |  | this_run | wf2 eligible-only n=15 (excludes ineligible H3_0011); single case; not comparable to 60-case aggregate means |
| our_single_case | wf2_diffab | h3_only | eligible-only (n=15) | TM-score Fab B+C (raw sum) | best | 227.7011 |  | 15 | higher |  | this_run | wf2 eligible-only n=15 (excludes ineligible H3_0011); single case; not comparable to 60-case aggregate means |
| our_single_case | wf2_diffab | h3_only | eligible-only (n=15) | lDDT window | mean | 0.6637 |  | 15 | higher |  | this_run | wf2 eligible-only n=15 (excludes ineligible H3_0011); single case; not comparable to 60-case aggregate means |
| our_single_case | wf2_diffab | h3_only | eligible-only (n=15) | lDDT window | median | 0.6587 |  | 15 | higher |  | this_run | wf2 eligible-only n=15 (excludes ineligible H3_0011); single case; not comparable to 60-case aggregate means |
| our_single_case | wf2_diffab | h3_only | eligible-only (n=15) | lDDT window | best | 0.7226 |  | 15 | higher |  | this_run | wf2 eligible-only n=15 (excludes ineligible H3_0011); single case; not comparable to 60-case aggregate means |
| our_single_case | wf2_diffab | h3_only | eligible-only (n=15) | lDDT Fab | mean | 0.9758 |  | 15 | higher |  | this_run | wf2 eligible-only n=15 (excludes ineligible H3_0011); single case; not comparable to 60-case aggregate means |
| our_single_case | wf2_diffab | h3_only | eligible-only (n=15) | lDDT Fab | median | 0.9754 |  | 15 | higher |  | this_run | wf2 eligible-only n=15 (excludes ineligible H3_0011); single case; not comparable to 60-case aggregate means |
| our_single_case | wf2_diffab | h3_only | eligible-only (n=15) | lDDT Fab | best | 0.9787 |  | 15 | higher |  | this_run | wf2 eligible-only n=15 (excludes ineligible H3_0011); single case; not comparable to 60-case aggregate means |
| our_single_case | wf2_diffab | h3_only | eligible-only (n=15) | DockQ | mean | 0.0002 |  | 15 | higher |  | this_run | wf2 eligible-only n=15 (excludes ineligible H3_0011); single case; not comparable to 60-case aggregate means |
| our_single_case | wf2_diffab | h3_only | eligible-only (n=15) | DockQ | median | 0.0002 |  | 15 | higher |  | this_run | wf2 eligible-only n=15 (excludes ineligible H3_0011); single case; not comparable to 60-case aggregate means |
| our_single_case | wf2_diffab | h3_only | eligible-only (n=15) | DockQ | best | 0.0002 |  | 15 | higher |  | this_run | wf2 eligible-only n=15 (excludes ineligible H3_0011); single case; not comparable to 60-case aggregate means |
| our_single_case | wf2_diffab | h3_only | eligible-only (n=15) | RMSD global no-refit (backbone, A) | mean | 4.1710 |  | 15 | lower | A | this_run | wf2 eligible-only n=15 (excludes ineligible H3_0011); single case; not comparable to 60-case aggregate means |
| our_single_case | wf2_diffab | h3_only | eligible-only (n=15) | RMSD global no-refit (backbone, A) | median | 4.1511 |  | 15 | lower | A | this_run | wf2 eligible-only n=15 (excludes ineligible H3_0011); single case; not comparable to 60-case aggregate means |
| our_single_case | wf2_diffab | h3_only | eligible-only (n=15) | RMSD global no-refit (backbone, A) | best | 2.7307 |  | 15 | lower | A | this_run | wf2 eligible-only n=15 (excludes ineligible H3_0011); single case; not comparable to 60-case aggregate means |
| our_single_case | wf2_diffab | h3_only | eligible-only (n=15) | RMSD global no-refit (CA, A) | mean | 4.1899 |  | 15 | lower | A | this_run | wf2 eligible-only n=15 (excludes ineligible H3_0011); single case; not comparable to 60-case aggregate means |
| our_single_case | wf2_diffab | h3_only | eligible-only (n=15) | RMSD global no-refit (CA, A) | median | 4.1541 |  | 15 | lower | A | this_run | wf2 eligible-only n=15 (excludes ineligible H3_0011); single case; not comparable to 60-case aggregate means |
| our_single_case | wf2_diffab | h3_only | eligible-only (n=15) | RMSD global no-refit (CA, A) | best | 2.7757 |  | 15 | lower | A | this_run | wf2 eligible-only n=15 (excludes ineligible H3_0011); single case; not comparable to 60-case aggregate means |
| our_single_case | wf2_diffab | h3_only | eligible-only (n=15) | RMSD local window (backbone, A) | mean | 2.7253 |  | 15 | lower | A | this_run | wf2 eligible-only n=15 (excludes ineligible H3_0011); single case; not comparable to 60-case aggregate means |
| our_single_case | wf2_diffab | h3_only | eligible-only (n=15) | RMSD local window (backbone, A) | median | 2.7855 |  | 15 | lower | A | this_run | wf2 eligible-only n=15 (excludes ineligible H3_0011); single case; not comparable to 60-case aggregate means |
| our_single_case | wf2_diffab | h3_only | eligible-only (n=15) | RMSD local window (backbone, A) | best | 2.1404 |  | 15 | lower | A | this_run | wf2 eligible-only n=15 (excludes ineligible H3_0011); single case; not comparable to 60-case aggregate means |
| our_single_case | wf2_diffab | h3_only | eligible-only (n=15) | RMSD local window (CA, A) | mean | 2.7934 |  | 15 | lower | A | this_run | wf2 eligible-only n=15 (excludes ineligible H3_0011); single case; not comparable to 60-case aggregate means |
| our_single_case | wf2_diffab | h3_only | eligible-only (n=15) | RMSD local window (CA, A) | median | 2.8911 |  | 15 | lower | A | this_run | wf2 eligible-only n=15 (excludes ineligible H3_0011); single case; not comparable to 60-case aggregate means |
| our_single_case | wf2_diffab | h3_only | eligible-only (n=15) | RMSD local window (CA, A) | best | 2.1963 |  | 15 | lower | A | this_run | wf2 eligible-only n=15 (excludes ineligible H3_0011); single case; not comparable to 60-case aggregate means |
| our_single_case | wf2_diffab | h3_only | eligible-only (n=15) | TM-score chain C (derived normalized) | mean | 0.9361 |  | 15 | lower |  | this_run | wf2 eligible-only n=15 (excludes ineligible H3_0011); single case; DERIVED normalized (raw_sum / native L_norm); not comparable to 60-case aggregate means |
| our_single_case | wf2_diffab | h3_only | eligible-only (n=15) | TM-score chain C (derived normalized) | median | 0.9368 |  | 15 | lower |  | this_run | wf2 eligible-only n=15 (excludes ineligible H3_0011); single case; DERIVED normalized (raw_sum / native L_norm); not comparable to 60-case aggregate means |
| our_single_case | wf2_diffab | h3_only | eligible-only (n=15) | TM-score chain C (derived normalized) | best | 0.9528 |  | 15 | lower |  | this_run | wf2 eligible-only n=15 (excludes ineligible H3_0011); single case; DERIVED normalized (raw_sum / native L_norm); not comparable to 60-case aggregate means |
| our_single_case | wf2_diffab | h3_only | eligible-only (n=15) | TM-score Fab B+C (derived normalized) | mean | 0.9596 |  | 15 | lower |  | this_run | wf2 eligible-only n=15 (excludes ineligible H3_0011); single case; DERIVED normalized (raw_sum / native L_norm); not comparable to 60-case aggregate means |
| our_single_case | wf2_diffab | h3_only | eligible-only (n=15) | TM-score Fab B+C (derived normalized) | median | 0.9605 |  | 15 | lower |  | this_run | wf2 eligible-only n=15 (excludes ineligible H3_0011); single case; DERIVED normalized (raw_sum / native L_norm); not comparable to 60-case aggregate means |
| our_single_case | wf2_diffab | h3_only | eligible-only (n=15) | TM-score Fab B+C (derived normalized) | best | 0.9689 |  | 15 | lower |  | this_run | wf2 eligible-only n=15 (excludes ineligible H3_0011); single case; DERIVED normalized (raw_sum / native L_norm); not comparable to 60-case aggregate means |
| our_single_case | wf3_antibmpnn | h3_only | raw | AAR | mean | 0.2566 |  | 8 | higher |  | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf3_antibmpnn | h3_only | raw | AAR | median | 0.2632 |  | 8 | higher |  | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf3_antibmpnn | h3_only | raw | AAR | best | 0.3158 |  | 8 | higher |  | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf3_antibmpnn | h3_only | raw | CAAR | mean | 0.0536 |  | 8 | higher |  | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf3_antibmpnn | h3_only | raw | CAAR | median | 0.0000 |  | 8 | higher |  | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf3_antibmpnn | h3_only | raw | CAAR | best | 0.1429 |  | 8 | higher |  | this_run | single case; not comparable to 60-case aggregate means |
| our_single_case | wf3_antibmpnn | h3_only | raw | TM-score chain C (raw sum) | mean | not_computable |  | 8 | higher |  | this_run | single case; definition in metrics.json#definitions |
| our_single_case | wf3_antibmpnn | h3_only | raw | TM-score Fab B+C (raw sum) | mean | not_computable |  | 8 | higher |  | this_run | single case; definition in metrics.json#definitions |
| our_single_case | wf3_antibmpnn | h3_only | raw | lDDT window | mean | not_computable |  | 8 | higher |  | this_run | single case; definition in metrics.json#definitions |
| our_single_case | wf3_antibmpnn | h3_only | raw | lDDT Fab | mean | not_computable |  | 8 | higher |  | this_run | single case; definition in metrics.json#definitions |
| our_single_case | wf3_antibmpnn | h3_only | raw | DockQ | mean | not_computable |  | 8 | higher |  | this_run | single case; definition in metrics.json#definitions |
| our_single_case | wf3_antibmpnn | h3_only | raw | RMSD global no-refit (backbone, A) | mean | not_computable |  | 8 | lower | A | this_run | single case; definition in metrics.json#definitions |
| our_single_case | wf3_antibmpnn | h3_only | raw | RMSD global no-refit (CA, A) | mean | not_computable |  | 8 | lower | A | this_run | single case; definition in metrics.json#definitions |
| our_single_case | wf3_antibmpnn | h3_only | raw | RMSD local window (backbone, A) | mean | not_computable |  | 8 | lower | A | this_run | single case; definition in metrics.json#definitions |
| our_single_case | wf3_antibmpnn | h3_only | raw | RMSD local window (CA, A) | mean | not_computable |  | 8 | lower | A | this_run | single case; definition in metrics.json#definitions |
| our_single_case | wf3_antibmpnn | h3_only | raw | TM-score chain C (derived normalized) | mean | not_computable |  | 8 | lower |  | this_run | single case; definition in metrics.json#definitions |
| our_single_case | wf3_antibmpnn | h3_only | raw | TM-score Fab B+C (derived normalized) | mean | not_computable |  | 8 | lower |  | this_run | single case; definition in metrics.json#definitions |
| published_aggregate_context | AbFlow KDD2026 | table1_style_60case | aggregate_60case | AAR | mean | 0.4234 | 0.1334 | 60 | higher |  | aggregate_context_60case_MAIN-quoted_from_reference.md_not_a_forecast | aggregate over 60-case RAbD test set; NOT a forecast and NOT a 5BV7 score; single-case rows above must not be blended with these |
| published_aggregate_context | AbFlow KDD2026 | table1_style_60case | aggregate_60case | TM-score | mean | 0.9736 | 0.009 | 60 | higher |  | aggregate_context_60case_MAIN-quoted_from_reference.md_not_a_forecast | aggregate over 60-case RAbD test set; NOT a forecast and NOT a 5BV7 score; single-case rows above must not be blended with these |
| published_aggregate_context | AbFlow KDD2026 | table1_style_60case | aggregate_60case | lDDT | mean | 0.8522 | 0.0216 | 60 | higher |  | aggregate_context_60case_MAIN-quoted_from_reference.md_not_a_forecast | aggregate over 60-case RAbD test set; NOT a forecast and NOT a 5BV7 score; single-case rows above must not be blended with these |
| published_aggregate_context | AbFlow KDD2026 | table1_style_60case | aggregate_60case | CAAR | mean | 0.2824 | 0.2037 | 60 | higher |  | aggregate_context_60case_MAIN-quoted_from_reference.md_not_a_forecast | aggregate over 60-case RAbD test set; NOT a forecast and NOT a 5BV7 score; single-case rows above must not be blended with these |
| published_aggregate_context | AbFlow KDD2026 | table1_style_60case | aggregate_60case | RMSD | mean | 8.25 | 4.55 | 60 | lower | A | aggregate_context_60case_MAIN-quoted_from_reference.md_not_a_forecast | aggregate over 60-case RAbD test set; NOT a forecast and NOT a 5BV7 score; single-case rows above must not be blended with these |
| published_aggregate_context | AbFlow KDD2026 | table1_style_60case | aggregate_60case | DockQ | mean | 0.423 | 0.161 | 60 | higher |  | aggregate_context_60case_MAIN-quoted_from_reference.md_not_a_forecast | aggregate over 60-case RAbD test set; NOT a forecast and NOT a 5BV7 score; single-case rows above must not be blended with these |
| published_aggregate_context | AbFlow KDD2026 | table2_style | aggregate_multi_cdr_full_atom | multi-CDR per-CDR RMSD H3 | mean | 1.83 |  |  | lower | A | aggregate_context_60case_MAIN-quoted_from_reference.md_not_a_forecast | separate Table-2 multi-CDR / full-atom evaluation; never merged with Table-1-style |
| published_aggregate_context | AbFlow KDD2026 | table2_style | aggregate_multi_cdr_full_atom | multi-CDR per-CDR RMSD H1 | mean | 0.63 |  |  | lower | A | aggregate_context_60case_MAIN-quoted_from_reference.md_not_a_forecast | separate Table-2 multi-CDR / full-atom evaluation; never merged with Table-1-style |
| published_aggregate_context | AbFlow KDD2026 | table2_style | aggregate_multi_cdr_full_atom | multi-CDR per-CDR RMSD H2 | mean | 0.55 |  |  | lower | A | aggregate_context_60case_MAIN-quoted_from_reference.md_not_a_forecast | separate Table-2 multi-CDR / full-atom evaluation; never merged with Table-1-style |
| published_aggregate_context | AbFlow KDD2026 | table2_style | aggregate_multi_cdr_full_atom | multi-CDR per-CDR RMSD L1 | mean | 0.64 |  |  | lower | A | aggregate_context_60case_MAIN-quoted_from_reference.md_not_a_forecast | separate Table-2 multi-CDR / full-atom evaluation; never merged with Table-1-style |
| published_aggregate_context | AbFlow KDD2026 | table2_style | aggregate_multi_cdr_full_atom | multi-CDR per-CDR RMSD L2 | mean | 0.25 |  |  | lower | A | aggregate_context_60case_MAIN-quoted_from_reference.md_not_a_forecast | separate Table-2 multi-CDR / full-atom evaluation; never merged with Table-1-style |
| published_aggregate_context | AbFlow KDD2026 | table2_style | aggregate_multi_cdr_full_atom | multi-CDR per-CDR RMSD L3 | mean | 0.65 |  |  | lower | A | aggregate_context_60case_MAIN-quoted_from_reference.md_not_a_forecast | separate Table-2 multi-CDR / full-atom evaluation; never merged with Table-1-style |
| published_aggregate_context | AbFlow KDD2026 | table2_style | aggregate_multi_cdr_full_atom | full-atom RMSD | mean | 1.102 |  |  | lower | A | aggregate_context_60case_MAIN-quoted_from_reference.md_not_a_forecast | separate Table-2 multi-CDR / full-atom evaluation; never merged with Table-1-style |
| published_aggregate_context | AbFlow KDD2026 | table2_style | aggregate_multi_cdr_full_atom | full-atom TM-score | mean | 0.9707 |  |  | higher |  | aggregate_context_60case_MAIN-quoted_from_reference.md_not_a_forecast | separate Table-2 multi-CDR / full-atom evaluation; never merged with Table-1-style |
| published_aggregate_context | AbFlow KDD2026 | table2_style | aggregate_multi_cdr_full_atom | full-atom lDDT | mean | 0.8151 |  |  | higher |  | aggregate_context_60case_MAIN-quoted_from_reference.md_not_a_forecast | separate Table-2 multi-CDR / full-atom evaluation; never merged with Table-1-style |
| published_aggregate_context | AbFlow KDD2026 | table2_style | aggregate_multi_cdr_full_atom | full-atom DockQ | mean | 0.431 |  |  | higher |  | aggregate_context_60case_MAIN-quoted_from_reference.md_not_a_forecast | separate Table-2 multi-CDR / full-atom evaluation; never merged with Table-1-style |
| lane_status | wf4_agcdr_diff |  |  |  |  | not_executed_runtime_contract_blocker |  | 0 |  |  | runs/wf4_agcdr_diff/job_record.json final_disposition | Boltzmann submit refused: structured delegate_task.assignment never froze tool_arguments/max_submissions; 0 submissions, 0 uploads, 0 charges |
| lane_status | wf5_igdesign |  |  |  |  | descoped_conditioning_incompatible |  | 0 |  |  | runs/wf5_igdesign/gate_check.md | IgDesign contract requires complete per-residue coordinates; coordinates-removed CDR-H3-masked conditioning NOT_CONFIRMED |
| lane_status | wf6_tooluniverse |  |  |  |  | feasibility_only_no_credentials |  | 0 |  |  | runs/wf6_tooluniverse/registry_findings.md | registry/keyless lookups feasible; no antibody generation capability and no credentials for gated endpoints |


</details>


[Evaluation guide](../../README.md).
