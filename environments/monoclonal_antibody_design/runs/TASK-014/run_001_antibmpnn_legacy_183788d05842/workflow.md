# FXI AntiBMPNN fixed-backbone redesign

**Task:** `TASK-014`  
**Run:** `run_001_antibmpnn_legacy_183788d05842`  
**Status:** completed

## Inputs and constraints

Osocimab Fv from 6HHC: VH 120 aa, VL 107 aa. Editable VH positions: 97–109 for HCDR3-only, or 26–33/51–58/97–109 for HCDR123. Framework and VL are fixed.

[Saved inputs](inputs/raw) include the prepared scientific inputs and submitted request settings. The [configuration snapshot](https://github.com/boltzmannlabs/science-environments/blob/92466771de5cf403bf6d1eea2d39079a06b75dfb/environments/monoclonal_antibody_design/runs/task_014_fxi_igdesign_cdr_redesign/run_001_antibmpnn_fixed_backbone/inputs/execution_records/full_config.json) retains the original execution configuration. Native sampling configurations are also retained with the corresponding raw output files.

## Workflow steps

| Step | Tool and settings | Recorded result |
| --- | --- | --- |
| Generate sequences | AntiBMPNN; 20 per scope | 40 samples |
| Verify and deduplicate | VL identity, VH length, protected residues and mask checks | 40 pass; 11 HCDR3 + 15 HCDR123 unique sequences |
| Select panel | Five sequences per scope | 10 candidate sequence pairs |
| Evaluate geometry | Boltz2; exact sequence checks; Cα framework fit | 10 candidate models + native control |

## Measurements and outcome

Best recovery is 0.6923 (HCDR3) and 0.7241 (HCDR123). Geometry leader t014r001_hcdr123_scope_s05 has AAR 0.6897, nine substitutions, Fv deviation 0.3978 Å and HCDR3 deviation 1.3367 Å from the predicted native Fv.

See the [completed report](../../../results/TASK-014/run_001_antibmpnn_legacy_183788d05842/scientific_report.md) and [task benchmark](../../../benchmark/evaluation/TASK-014/comparisons/agent_scientist_vs_specialist.md) for numerical tables and comparator definitions. This workflow describes the saved execution; no prediction was rerun during documentation preparation.

## Execution evidence

- [Tool and method records](https://github.com/boltzmannlabs/science-environments/blob/92466771de5cf403bf6d1eea2d39079a06b75dfb/environments/monoclonal_antibody_design/runs/task_014_fxi_igdesign_cdr_redesign/run_001_antibmpnn_fixed_backbone/inputs/execution_records/tool_details.json)
- [Recorded activity summary](logs/agent_scientist_log.md)
- [Execution summary](logs/execution_summary.md)
- [Artifact inventory](https://github.com/boltzmannlabs/science-environments/blob/92466771de5cf403bf6d1eea2d39079a06b75dfb/environments/monoclonal_antibody_design/runs/task_014_fxi_igdesign_cdr_redesign/run_001_antibmpnn_fixed_backbone/inputs/saved_artifacts.csv)
