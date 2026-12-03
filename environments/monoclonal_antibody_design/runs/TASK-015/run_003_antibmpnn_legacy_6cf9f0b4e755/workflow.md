# IL-36R AntiBMPNN HCDR3 redesign

**Task:** `TASK-015`  
**Run:** `run_003_antibmpnn_legacy_6cf9f0b4e755`  
**Status:** completed

## Inputs and constraints

Prepared Spesolimab–IL-36R complex from 6U6U. Editable VH positions 97–108; native light chain, framework and HCDR1/2 remain fixed.

[Saved inputs](inputs/raw) include the prepared scientific inputs and submitted request settings. The [configuration snapshot](https://github.com/boltzmannlabs/science-environments/blob/92466771de5cf403bf6d1eea2d39079a06b75dfb/environments/monoclonal_antibody_design/runs/task_015_il36r_igdesign_cdr_redesign/run_006_specialist_20261130/inputs/execution_records/base_run_snapshots/run_005_boltz2_fv_structural_consistency/agent_config.json) retains the original execution configuration. Native sampling configurations are also retained with the corresponding raw output files.

## Workflow steps

| Step | Tool and settings | Recorded result |
| --- | --- | --- |
| Prepare complex | Saved H/L/antigen structure and declared edit mask | Exact native-chain mapping |
| Generate sequences | AntiBMPNN; 40 samples | 40 native output rows |
| Record evaluation panel | Three sequences selected in descending reported score order | Fixed panel; lower NLL is preferred |
| Evaluate panel | Shared Boltz2 evaluation | See run_005 |

## Measurements and outcome

Three recorded sequence pairs were evaluated in run_005. The selection used descending AntiBMPNN score, while the tool score is a negative log likelihood for which lower is preferred. Historical panel identifiers are retained; they do not indicate best-likelihood sequences.

See the [completed report](../../../results/TASK-015/run_003_antibmpnn_legacy_6cf9f0b4e755/scientific_report.md) and [task benchmark](../../../benchmark/evaluation/TASK-015/comparisons/agent_scientist_vs_specialist.md) for numerical tables and comparator definitions. This workflow describes the saved execution; no prediction was rerun during documentation preparation.

## Execution evidence

- [Tool and method records](https://github.com/boltzmannlabs/science-environments/blob/92466771de5cf403bf6d1eea2d39079a06b75dfb/environments/monoclonal_antibody_design/runs/task_015_il36r_igdesign_cdr_redesign/run_003_antibmpnn_hcdr3_redesign/inputs/execution_records/tool_details.json)
- [Recorded activity summary](logs/agent_scientist_log.md)
- [Execution summary](logs/execution_summary.md)
- [Artifact inventory](https://github.com/boltzmannlabs/science-environments/blob/92466771de5cf403bf6d1eea2d39079a06b75dfb/environments/monoclonal_antibody_design/runs/task_015_il36r_igdesign_cdr_redesign/run_003_antibmpnn_hcdr3_redesign/inputs/saved_artifacts.csv)
