# TREM2 IgDesign heavy-CDR redesign

**Task:** `TASK-009`  
**Run:** `run_002_igdesign_legacy_781f05b0f194`  
**Status:** completed

## Inputs and constraints

Paired reference VH/VL and prepared TREM2 complex. The native heavy CDRs are redesigned while VL and VH framework are fixed. Exact regions, conditioning and sampling settings are retained in inputs/hcdr123_trem2.yaml.

[Saved inputs](inputs) include the prepared scientific inputs and submitted request settings. The [configuration snapshot](https://github.com/boltzmannlabs/science-environments/blob/92466771de5cf403bf6d1eea2d39079a06b75dfb/environments/monoclonal_antibody_design/runs/task_009_trem2_scfv_design/run_002_igdesign_local/inputs/execution_records/full_config.json) retains the original execution configuration. Native sampling configurations are also retained with the corresponding raw output files.

## Workflow steps

| Step | Tool and settings | Recorded result |
| --- | --- | --- |
| Prepare conditioning | Reference complex and heavy-CDR mask | Paired light-chain and antigen context |
| Generate sequences | IgDesign; 100 samples | 100 native candidate rows |
| Apply sequence gates | Protected-residue and sequence checks | 95 passing unique candidates |
| Evaluate complexes | Boltz2; exact model sequence verification | 4 accepted candidate predictions |

## Measurements and outcome

Best candidate cand067: ipTM 0.8618, pTM 0.9198; matched reference ipTM 0.8987. Four candidates span ipTM 0.7326–0.8618.

See the [completed report](../../../results/TASK-009/run_002_igdesign_legacy_781f05b0f194/scientific_report.md) and [task benchmark](../../../benchmark/evaluation/TASK-009/comparisons/agent_scientist_vs_specialist.md) for numerical tables and comparator definitions. This workflow describes the saved execution; no prediction was rerun during documentation preparation.

## Execution evidence

- [Tool and method records](https://github.com/boltzmannlabs/science-environments/blob/92466771de5cf403bf6d1eea2d39079a06b75dfb/environments/monoclonal_antibody_design/runs/task_009_trem2_scfv_design/run_002_igdesign_local/inputs/execution_records/tool_details.json)
- [Recorded activity summary](logs/agent_scientist_log.md)
- [Execution summary](logs/execution_summary.md)
- [Artifact inventory](https://github.com/boltzmannlabs/science-environments/blob/92466771de5cf403bf6d1eea2d39079a06b75dfb/environments/monoclonal_antibody_design/runs/task_009_trem2_scfv_design/run_002_igdesign_local/inputs/saved_artifacts.csv)
