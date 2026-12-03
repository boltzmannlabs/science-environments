# IL-36R IgDesign HCDR123 reconstruction

**Task:** `TASK-015`  
**Run:** `run_002_igdesign_legacy_abc58515aa55`  
**Status:** completed

## Inputs and constraints

Same Spesolimab Fv. Editable VH positions 26–33, 51–58 and 97–108; VL and VH framework remain fixed.

[Saved inputs](inputs) include the prepared scientific inputs and submitted request settings. The [configuration snapshot](https://github.com/boltzmannlabs/science-environments/blob/92466771de5cf403bf6d1eea2d39079a06b75dfb/environments/monoclonal_antibody_design/runs/task_015_il36r_igdesign_cdr_redesign/run_006_specialist_20261130/inputs/execution_records/base_run_snapshots/run_005_boltz2_fv_structural_consistency/agent_config.json) retains the original execution configuration. Native sampling configurations are also retained with the corresponding raw output files.

## Workflow steps

| Step | Tool and settings | Recorded result |
| --- | --- | --- |
| Generate 1-shot | IgDesign; saved one-sample configuration | 1 sample |
| Generate 100-sample pool | IgDesign; separate saved configuration | 100 samples |
| Measure recovery | Per-CDR position identity | 101 samples; separate per-CDR maxima |
| Select evaluation entries | Ascending summed CDR cross-entropy loss | 3 panel members evaluated in run_005 |

## Measurements and outcome

1-shot HCDR1/2/3 AAR: 0.7500/0.6250/0.5833. Per-CDR maxima over 100 samples: 1.0000/0.7500/0.8333; these maxima need not occur in one sequence.

See the [completed report](../../../results/TASK-015/run_002_igdesign_legacy_abc58515aa55/scientific_report.md) and [task benchmark](../../../benchmark/evaluation/TASK-015/comparisons/agent_scientist_vs_specialist.md) for numerical tables and comparator definitions. This workflow describes the saved execution; no prediction was rerun during documentation preparation.

## Execution evidence

- [Tool and method records](https://github.com/boltzmannlabs/science-environments/blob/92466771de5cf403bf6d1eea2d39079a06b75dfb/environments/monoclonal_antibody_design/runs/task_015_il36r_igdesign_cdr_redesign/run_002_igdesign_hcdr123_native_reconstruction/inputs/execution_records/tool_details.json)
- [Recorded activity summary](logs/agent_scientist_log.md)
- [Execution summary](logs/execution_summary.md)
- [Artifact inventory](https://github.com/boltzmannlabs/science-environments/blob/92466771de5cf403bf6d1eea2d39079a06b75dfb/environments/monoclonal_antibody_design/runs/task_015_il36r_igdesign_cdr_redesign/run_002_igdesign_hcdr123_native_reconstruction/inputs/saved_artifacts.csv)
