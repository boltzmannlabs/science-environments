# IL-36R IgDesign HCDR3 reconstruction

**Task:** `TASK-015`  
**Run:** `run_001_igdesign_legacy_2ff959a69c74`  
**Status:** completed

## Inputs and constraints

Spesolimab Fv from 6U6U: VH 119 aa, VL 108 aa. Only VH 97–108 is editable; native VL, framework and HCDR1/2 remain fixed.

[Saved inputs](inputs) include the prepared scientific inputs and submitted request settings. The [configuration snapshot](https://github.com/boltzmannlabs/science-environments/blob/92466771de5cf403bf6d1eea2d39079a06b75dfb/environments/monoclonal_antibody_design/runs/task_015_il36r_igdesign_cdr_redesign/run_006_specialist_20261130/inputs/execution_records/base_run_snapshots/run_005_boltz2_fv_structural_consistency/agent_config.json) retains the original execution configuration. Native sampling configurations are also retained with the corresponding raw output files.

## Workflow steps

| Step | Tool and settings | Recorded result |
| --- | --- | --- |
| Generate 1-shot | IgDesign; saved one-sample configuration | 1 sample |
| Generate 100-sample pool | IgDesign; separate saved configuration | 100 samples |
| Measure native recovery | Per-CDR position identity | HCDR3 AAR for 101 samples |
| Select evaluation entries | Ascending HCDR3 cross-entropy loss; distinct recorded sequences | 3 panel members evaluated in run_005 |

## Measurements and outcome

HCDR3 AAR: 1-shot 0.5833; maximum over the separate 100-sample pool 0.8333. Structural evaluation is retained in run_005.

See the [completed report](../../../results/TASK-015/run_001_igdesign_legacy_2ff959a69c74/scientific_report.md) and [task benchmark](../../../benchmark/evaluation/TASK-015/comparisons/agent_scientist_vs_specialist.md) for numerical tables and comparator definitions. This workflow describes the saved execution; no prediction was rerun during documentation preparation.

## Execution evidence

- [Tool and method records](https://github.com/boltzmannlabs/science-environments/blob/92466771de5cf403bf6d1eea2d39079a06b75dfb/environments/monoclonal_antibody_design/runs/task_015_il36r_igdesign_cdr_redesign/run_001_igdesign_hcdr3_native_reconstruction/inputs/execution_records/tool_details.json)
- [Recorded activity summary](logs/agent_scientist_log.md)
- [Execution summary](logs/execution_summary.md)
- [Artifact inventory](https://github.com/boltzmannlabs/science-environments/blob/92466771de5cf403bf6d1eea2d39079a06b75dfb/environments/monoclonal_antibody_design/runs/task_015_il36r_igdesign_cdr_redesign/run_001_igdesign_hcdr3_native_reconstruction/inputs/saved_artifacts.csv)
