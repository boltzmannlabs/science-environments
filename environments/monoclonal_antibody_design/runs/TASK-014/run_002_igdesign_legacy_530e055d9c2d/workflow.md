# FXI IgDesign masked native reconstruction

**Task:** `TASK-014`  
**Run:** `run_002_igdesign_legacy_530e055d9c2d`  
**Status:** completed

## Inputs and constraints

Same Osocimab VH/VL and masks as run_001. The saved YAML configurations specify separate 1-shot and 100-sample executions for HCDR3 and HCDR123.

[Saved inputs](inputs/raw) include the prepared scientific inputs and submitted request settings. The [configuration snapshot](https://github.com/boltzmannlabs/science-environments/blob/92466771de5cf403bf6d1eea2d39079a06b75dfb/environments/monoclonal_antibody_design/runs/task_014_fxi_igdesign_cdr_redesign/run_002_igdesign_native_reconstruction/inputs/execution_records/full_config.json) retains the original execution configuration. Native sampling configurations are also retained with the corresponding raw output files.

## Workflow steps

| Step | Tool and settings | Recorded result |
| --- | --- | --- |
| Generate samples | IgDesign; 1 + 100 samples per scope | 202 samples |
| Verify and deduplicate | Native framework/VL preservation and sequence identity | 158 unique sequences |
| Measure native recovery | Position-aligned designed-scope AAR | 1-shot and best-of-100 endpoints |
| Evaluate geometry | Five designs per scope; Boltz2; Cα framework fit | 10 candidate models + native control |

## Measurements and outcome

Designed-scope AAR is 0.6923/0.8462 for HCDR3 1-shot/best-of-100 and 0.7241/0.7931 for HCDR123. t014r002_hcdr3_best100_012 has HCDR3 deviation 1.3144 Å and Fv deviation 0.4382 Å from the predicted native Fv.

See the [completed report](../../../results/TASK-014/run_002_igdesign_legacy_530e055d9c2d/scientific_report.md) and [task benchmark](../../../benchmark/evaluation/TASK-014/comparisons/agent_scientist_vs_specialist.md) for numerical tables and comparator definitions. This workflow describes the saved execution; no prediction was rerun during documentation preparation.

## Execution evidence

- [Tool and method records](https://github.com/boltzmannlabs/science-environments/blob/92466771de5cf403bf6d1eea2d39079a06b75dfb/environments/monoclonal_antibody_design/runs/task_014_fxi_igdesign_cdr_redesign/run_002_igdesign_native_reconstruction/inputs/execution_records/tool_details.json)
- [Recorded activity summary](logs/agent_scientist_log.md)
- [Execution summary](logs/execution_summary.md)
- [Artifact inventory](https://github.com/boltzmannlabs/science-environments/blob/92466771de5cf403bf6d1eea2d39079a06b75dfb/environments/monoclonal_antibody_design/runs/task_014_fxi_igdesign_cdr_redesign/run_002_igdesign_native_reconstruction/inputs/saved_artifacts.csv)
