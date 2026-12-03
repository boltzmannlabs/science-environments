# IL-36R AntiBMPNN HCDR123 redesign

**Task:** `TASK-015`  
**Run:** `run_004_antibmpnn_legacy_9d9b882000c9`  
**Status:** completed

## Inputs and constraints

Same Spesolimab–IL-36R prepared complex. Editable VH positions 26–33, 51–58 and 97–108; light chain and VH framework remain fixed.

[Saved inputs](inputs/raw) include the prepared scientific inputs and submitted request settings. The [configuration snapshot](https://github.com/boltzmannlabs/science-environments/blob/92466771de5cf403bf6d1eea2d39079a06b75dfb/environments/monoclonal_antibody_design/runs/task_015_il36r_igdesign_cdr_redesign/run_006_specialist_20261130/inputs/execution_records/base_run_snapshots/run_005_boltz2_fv_structural_consistency/agent_config.json) retains the original execution configuration. Native sampling configurations are also retained with the corresponding raw output files.

## Workflow steps

| Step | Tool and settings | Recorded result |
| --- | --- | --- |
| Prepare complex | Saved H/L/antigen structure and declared edit mask | Exact native-chain mapping |
| Generate sequences | AntiBMPNN; 40 samples | 40 native output rows |
| Record evaluation panel | Three sequences selected in descending reported score order | Fixed panel; lower NLL is preferred |
| Evaluate panel | Shared Boltz2 evaluation | See run_005 |

## Measurements and outcome

Three recorded sequence pairs were evaluated in run_005. AntiBMPNN selection used descending negative log likelihood, so the fixed panel is not a best-likelihood selection from the generation pool.

See the [completed report](../../../results/TASK-015/run_004_antibmpnn_legacy_9d9b882000c9/scientific_report.md) and [task benchmark](../../../benchmark/evaluation/TASK-015/comparisons/agent_scientist_vs_specialist.md) for numerical tables and comparator definitions. This workflow describes the saved execution; no prediction was rerun during documentation preparation.

## Execution evidence

- [Tool and method records](https://github.com/boltzmannlabs/science-environments/blob/92466771de5cf403bf6d1eea2d39079a06b75dfb/environments/monoclonal_antibody_design/runs/task_015_il36r_igdesign_cdr_redesign/run_004_antibmpnn_hcdr123_redesign/inputs/execution_records/tool_details.json)
- [Recorded activity summary](logs/agent_scientist_log.md)
- [Execution summary](logs/execution_summary.md)
- [Artifact inventory](https://github.com/boltzmannlabs/science-environments/blob/92466771de5cf403bf6d1eea2d39079a06b75dfb/environments/monoclonal_antibody_design/runs/task_015_il36r_igdesign_cdr_redesign/run_004_antibmpnn_hcdr123_redesign/inputs/saved_artifacts.csv)
