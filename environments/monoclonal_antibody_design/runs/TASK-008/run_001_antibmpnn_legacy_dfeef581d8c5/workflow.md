# Cetuximab CDR redesign and matched complex evaluation

**Task:** `TASK-008`  
**Run:** `run_001_antibmpnn_legacy_dfeef581d8c5`  
**Status:** completed

## Inputs and constraints

Prepared 1YY9 Fv and 613-residue EGFR construct. VH 119 aa, VL 107 aa; scFv linker `(G4S)3`. Editable variable-domain positions: VH 26–32, 52–56, 98–108; VL 24–34, 50–56, 89–97. Framework and linker are fixed.

[Saved inputs](inputs) include the prepared scientific inputs and submitted request settings. The [configuration snapshot](https://github.com/boltzmannlabs/science-environments/blob/92466771de5cf403bf6d1eea2d39079a06b75dfb/environments/monoclonal_antibody_design/runs/task_008_egfr_scfv_design/run_001_antibmpnn_matched/inputs/execution_records/full_config.json) retains the original execution configuration. Native sampling configurations are also retained with the corresponding raw output files.

## Workflow steps

| Step | Tool and settings | Recorded result |
| --- | --- | --- |
| Prepare reference | PDB extraction; ANARCI Chothia numbering | Exact parent VH/VL sequence match |
| Generate sequences | AntiBMPNN; 20 samples; H/L CDR edits | 20 recorded candidates |
| Screen sequences | Mask, uniqueness, cysteine, glycosylation-sequon and sequence-property checks | 6 selected candidates |
| Evaluate complexes | Boltz2; same EGFR construct and conditions for designs and reference | 6 candidate models + native control |

## Measurements and outcome

Highest candidate ipTM: cet_008_r1_s15, 0.8549; matched native control 0.9065. No candidate improves the reference interface score.

See the [completed report](../../../results/TASK-008/run_001_antibmpnn_legacy_dfeef581d8c5/scientific_report.md) and [task benchmark](../../../benchmark/evaluation/TASK-008/comparisons/agent_scientist_vs_specialist.md) for numerical tables and comparator definitions. This workflow describes the saved execution; no prediction was rerun during documentation preparation.

## Execution evidence

- [Tool and method records](https://github.com/boltzmannlabs/science-environments/blob/92466771de5cf403bf6d1eea2d39079a06b75dfb/environments/monoclonal_antibody_design/runs/task_008_egfr_scfv_design/run_001_antibmpnn_matched/inputs/execution_records/tool_details.json)
- [Recorded activity summary](logs/agent_scientist_log.md)
- [Execution summary](logs/execution_summary.md)
- [Artifact inventory](https://github.com/boltzmannlabs/science-environments/blob/92466771de5cf403bf6d1eea2d39079a06b75dfb/environments/monoclonal_antibody_design/runs/task_008_egfr_scfv_design/run_001_antibmpnn_matched/inputs/saved_artifacts.csv)
