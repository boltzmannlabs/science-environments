# TREM2 reference-backbone AntiBMPNN redesign

**Task:** `TASK-009`  
**Run:** `run_001_antibmpnn_legacy_b034ac9f3d2d`  
**Status:** completed

## Inputs and constraints

Saved reference scFv, prepared TREM2 construct and chain-local CDR mask. VH/VL framework residues and the scFv linker are protected; exact masks and numbering are retained in inputs/cdr_mask.json and inputs/imgt_numbering.json.

[Saved inputs](inputs) include the prepared scientific inputs and submitted request settings. The [configuration snapshot](https://github.com/boltzmannlabs/science-environments/blob/92466771de5cf403bf6d1eea2d39079a06b75dfb/environments/monoclonal_antibody_design/runs/task_009_trem2_scfv_design/run_006_antibmpnn_epitope_abgen_normal_20261114/inputs/observed_source_artifacts/run_001_antibmpnn_matched/inputs/execution_records/full_config.json) retains the original execution configuration. Native sampling configurations are also retained with the corresponding raw output files.

## Workflow steps

| Step | Tool and settings | Recorded result |
| --- | --- | --- |
| Verify reference | Saved structures, CDR numbering and TREM2 construct | Matched native control |
| Generate sequences | AntiBMPNN; 40 samples | 40 candidates |
| Apply sequence gates | CDR-only substitutions and identity checks | 40 pass; 39 unique sequences |
| Evaluate complexes | Boltz2, verified exact submitted VH/VL | 4 candidate predictions |

## Measurements and outcome

Candidate ipTM 0.3062–0.7969; matched native control 0.8987. cand13_T009-C13 is excluded from follow-up because of low interface confidence; its measured result is retained.

See the [completed report](../../../results/TASK-009/run_001_antibmpnn_legacy_b034ac9f3d2d/scientific_report.md) and [task benchmark](../../../benchmark/evaluation/TASK-009/comparisons/agent_scientist_vs_specialist.md) for numerical tables and comparator definitions. This workflow describes the saved execution; no prediction was rerun during documentation preparation.

## Execution evidence

- [Tool and method records](https://github.com/boltzmannlabs/science-environments/blob/92466771de5cf403bf6d1eea2d39079a06b75dfb/environments/monoclonal_antibody_design/runs/task_009_trem2_scfv_design/run_001_antibmpnn_matched/inputs/execution_records/tool_details.json)
- [Recorded activity summary](logs/agent_scientist_log.md)
- [Execution summary](logs/execution_summary.md)
- [Artifact inventory](https://github.com/boltzmannlabs/science-environments/blob/92466771de5cf403bf6d1eea2d39079a06b75dfb/environments/monoclonal_antibody_design/runs/task_009_trem2_scfv_design/run_001_antibmpnn_matched/inputs/saved_artifacts.csv)
