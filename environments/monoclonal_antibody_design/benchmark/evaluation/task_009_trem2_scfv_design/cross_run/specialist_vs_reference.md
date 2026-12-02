# Task 9: Antibody specialist vs reference — trem2 scfv design

Task **9** · 4 Agent Scientist and 1 specialist scientific records · 3 linked chat records. Repeated tables and chat views retain their identities and are not counted as independent experiments.

[Published reference and metric definitions](../../../definitions/task_009_trem2_scfv_design/reference.md).

[Agent Scientist vs reference](agent_scientist_vs_reference.md) · [Antibody specialist vs reference](specialist_vs_reference.md) · [Agent Scientist vs antibody specialist](agent_scientist_vs_specialist.md)

## Best verified specialist results

TREM2 best candidate ipTM 0.8618; matched reference 0.8987. Accepted earlier predictions are reused.

The highlighted result is metric-specific. The complete tables below include every available specialist workflow and saved revision; distinct protocols have separate leaders.

## Runs included

| Run / evidence record | Mode | Recorded status | Evidence type | Files |
|---|---|---|---|---|
| run_005_specialist_20261130 | specialist | completed | scientific record | [run](../../../../runs/task_009_trem2_scfv_design/run_005_specialist_20261130/run.json) · [config](../../../../config/tasks/task_009_trem2_scfv_design/run_005_specialist_20261130.json) · [results](../../../../results/task_009_trem2_scfv_design/run_005_specialist_20261130/REPORT.md) |
| run_007_antibody_tool_readiness_specialist_20261124 | specialist | partial | chat: task9_subagent_before_discovery_20261125T050234Z | [run](../../../../runs/task_009_trem2_scfv_design/run_007_antibody_tool_readiness_specialist_20261124/run.json) · [config](../../../../config/tasks/task_009_trem2_scfv_design/run_007_antibody_tool_readiness_specialist_20261124.json) · [results](../../../../results/task_009_trem2_scfv_design/run_007_antibody_tool_readiness_specialist_20261124/REPORT.md) |
| run_008_boltz2_result_review_specialist_20261125 | specialist | partial | chat: task9_subagent | [run](../../../../runs/task_009_trem2_scfv_design/run_008_boltz2_result_review_specialist_20261125/run.json) · [config](../../../../config/tasks/task_009_trem2_scfv_design/run_008_boltz2_result_review_specialist_20261125.json) · [results](../../../../results/task_009_trem2_scfv_design/run_008_boltz2_result_review_specialist_20261125/REPORT.md) |

Reference columns distinguish published literature values from executed native/parent controls. Leaders apply to the stated metric, predictor, construct and sample scope. Score changes are computational results.

## Workflow outcomes

### run_005_specialist_20261130

[Scientific report](../../../../results/task_009_trem2_scfv_design/run_005_specialist_20261130/scientific_report.md).

Saved shortlist, first five rows (original selection order).

| rank | candidate_id | run | method | iptm | ptm | delta_iptm_vs_control | status | exclusion_reason | notes |
|---|---|---|---|---|---|---|---|---|---|
| 1 | cand067 | run_002_igdesign_local | R2 IgDesign VH-CDR redesign (v3 echo-verified) | 0.8618 | 0.9198 | -0.0369 | evaluated_sequence_verified |  | run_002 v3 corrected panel (H1+H2+H3); PDB echo-exact; complex pLDDT from matched as-submitted job (same complex protocol) |
| 2 | cand016 | run_002_igdesign_local | R2 IgDesign VH-CDR redesign (v3 echo-verified) | 0.8247 | 0.9047 | -0.0740 | evaluated_sequence_verified |  | run_002 v3 corrected panel (H1+H2+H3); PDB echo-exact; complex pLDDT from matched as-submitted job (same complex protocol) |
| 3 | cand019 | run_002_igdesign_local | R2 IgDesign VH-CDR redesign (v3 echo-verified) | 0.8193 | 0.9088 | -0.0794 | evaluated_sequence_verified |  | run_002 v3 corrected panel (H1+H2+H3); PDB echo-exact; complex pLDDT from matched as-submitted job (same complex protocol) |
| 4 | cand10_T009-C10 | run_001_antibmpnn_matched | R1 AntiBMPNN backbone-first CDR design | 0.7969 | 0.8913 | -0.1018 | included |  | run_001 v2 corrected Boltz2 panel; echo-exact sequence verified |
| 5 | cand33_T009-C33 | run_001_antibmpnn_matched | R1 AntiBMPNN backbone-first CDR design | 0.7439 | 0.8736 | -0.1548 | included |  | run_001 v2 corrected Boltz2 panel; echo-exact sequence verified |

[Complete shortlist](../../../../results/task_009_trem2_scfv_design/run_005_specialist_20261130/shortlist.csv).

## Highlighted endpoint

![Specialist computational results](figures/specialist_results.png)

## Complete benchmark tables

Each table preserves its original columns, units, sampling labels and comparison scope. Named revisions are retained as revisions, not additional experiments. Chat-observed tables document saved evidence and do not independently establish who generated it.

<details>
<summary>Table 1: scientific table — 5 rows</summary>


Records: `run_005_specialist_20261130`, `run_008_boltz2_result_review_specialist_20261125`.


[benchmark_comparison.csv](../../../../results/task_009_trem2_scfv_design/run_005_specialist_20261130/benchmark_comparison.csv). Byte-identical copies are displayed once.


| metric | published_catalog | published_scope | executed_matched_control | control_scope | best_candidate_value | best_candidate_id | best_delta_vs_control | units | direction | comparability_note |
|---|---|---|---|---|---|---|---|---|---|---|
| Boltz2 ipTM | 0.900959 | source Boltz2_Binder_SS complex | 0.8987 | matched execution control, identical prepared complex inputs | 0.8618 | cand067 | -0.0369 | 0-1 | higher | catalog settings not established; matched control used for all deltas. Best candidate is highest-scoring evaluated candidate carrying this endpoint (PDE reported only where the candidate's matched job recorded it). |
| Boltz2 pTM | 0.932781 | source Boltz2_Binder_SS complex | 0.9316 | matched execution control, identical prepared complex inputs | 0.9198 | cand067 | -0.0118 | 0-1 | higher | catalog settings not established; matched control used for all deltas. Best candidate is highest-scoring evaluated candidate carrying this endpoint (PDE reported only where the candidate's matched job recorded it). |
| Boltz2 complex pLDDT | 0.928987 | source Boltz2_Binder_SS complex | 0.9424 | matched execution control, identical prepared complex inputs | 0.9182 | cand067 | -0.0242 | raw 0-1 | higher | catalog settings not established; matched control used for all deltas. Best candidate is highest-scoring evaluated candidate carrying this endpoint (PDE reported only where the candidate's matched job recorded it). |
| Boltz2 complex PDE | 0.397027 | source Boltz2_Binder_SS complex | 0.3989 | matched execution control, identical prepared complex inputs | 0.5012 | cand10_T009-C10 | 0.1023 | angstrom-like (raw 0-1 scale, source) | lower | catalog settings not established; matched control used for all deltas. Best candidate is highest-scoring evaluated candidate carrying this endpoint (PDE reported only where the candidate's matched job recorded it). |
| optimization outcome |  |  | negative | all 15 candidates vs matched control | 0.8618 | cand067 | -0.0369 | ipTM | higher | No candidate improves on matched reference ipTM. Valid negative; not forced positive. |


</details>


[Evaluation guide](../../README.md).
