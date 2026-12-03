# TREM2 AgCDR backbone diversification and inverse folding

**Task:** `TASK-009`  
**Run:** `run_003_agcdr_legacy_52a2a763a641`  
**Status:** completed

## Inputs and constraints

Prepared reference Fv and TREM2 antigen structures. AgCDR generates eight backbone samples; the evaluated sequence panel comes from sample 7. Framework and chain-local CDR constraints are checked before selection.

[Saved inputs](inputs) include the prepared scientific inputs and submitted request settings. The [configuration snapshot](https://github.com/boltzmannlabs/science-environments/blob/92466771de5cf403bf6d1eea2d39079a06b75dfb/environments/monoclonal_antibody_design/runs/task_009_trem2_scfv_design/run_003_agcdr_backbone/inputs/execution_records/full_config.json) retains the original execution configuration. Native sampling configurations are also retained with the corresponding raw output files.

## Workflow steps

| Step | Tool and settings | Recorded result |
| --- | --- | --- |
| Diversify backbone | AgCDR; 8 samples, 10 steps | 8 backbone samples |
| Select backbone | Recorded sample-7 backbone | One backbone for sequence generation |
| Generate sequences | Local AntiBMPNN; 40 samples | 40 candidate sequences |
| Evaluate complexes | Boltz2; exact sequence identity check | 4 predictions; cand032 retained |

## Measurements and outcome

Best candidate cand032: ipTM 0.7413, pTM 0.8636; matched reference ipTM 0.8987. The full evaluated range is 0.3633–0.7413.

See the [completed report](../../../results/TASK-009/run_003_agcdr_legacy_52a2a763a641/scientific_report.md) and [task benchmark](../../../benchmark/evaluation/TASK-009/comparisons/agent_scientist_vs_specialist.md) for numerical tables and comparator definitions. This workflow describes the saved execution; no prediction was rerun during documentation preparation.

## Execution evidence

- [Tool and method records](https://github.com/boltzmannlabs/science-environments/blob/92466771de5cf403bf6d1eea2d39079a06b75dfb/environments/monoclonal_antibody_design/runs/task_009_trem2_scfv_design/run_003_agcdr_backbone/inputs/execution_records/tool_details.json)
- [Recorded activity summary](logs/agent_scientist_log.md)
- [Execution summary](logs/execution_summary.md)
- [Artifact inventory](https://github.com/boltzmannlabs/science-environments/blob/92466771de5cf403bf6d1eea2d39079a06b75dfb/environments/monoclonal_antibody_design/runs/task_009_trem2_scfv_design/run_003_agcdr_backbone/inputs/saved_artifacts.csv)
