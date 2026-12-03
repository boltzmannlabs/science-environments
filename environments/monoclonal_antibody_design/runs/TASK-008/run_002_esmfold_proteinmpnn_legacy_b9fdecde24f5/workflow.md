# ESMFold and ProteinMPNN evaluation of the fixed EGFR panel

**Task:** `TASK-008`  
**Run:** `run_002_esmfold_proteinmpnn_legacy_b9fdecde24f5`  
**Status:** completed

## Inputs and constraints

The six selected sequences from run_001 and its native reference, each a 241-residue VH–linker–VL scFv. This run evaluates the supplied panel without generating new designs.

[Saved inputs](inputs) include the prepared scientific inputs and submitted request settings. The [configuration snapshot](https://github.com/boltzmannlabs/science-environments/blob/92466771de5cf403bf6d1eea2d39079a06b75dfb/environments/monoclonal_antibody_design/runs/task_008_egfr_scfv_design/run_002_esmfold_proteinmpnn_evaluation/inputs/execution_records/full_config.json) retains the original execution configuration. Native sampling configurations are also retained with the corresponding raw output files.

## Workflow steps

| Step | Tool and settings | Recorded result |
| --- | --- | --- |
| Prepare panel | Saved FASTA and run_001 shortlist | 7 sequences |
| Predict scFv structures | ESMFold | 7 accepted single-chain models |
| Score sequences | ProteinMPNN score-only on each sequence’s own ESMFold backbone | Negative log likelihood; lower is preferred |
| Summarize | Whole-scFv confidence and sequence properties | Seven-row metrics table |

## Measurements and outcome

Candidate ESMFold pLDDT 85.07–85.84; reference 85.40. Lowest candidate own-backbone ProteinMPNN NLL: cet_008_r1_s18, 1.4510; reference 1.4692.

See the [completed report](../../../results/TASK-008/run_002_esmfold_proteinmpnn_legacy_b9fdecde24f5/scientific_report.md) and [task benchmark](../../../benchmark/evaluation/TASK-008/comparisons/agent_scientist_vs_specialist.md) for numerical tables and comparator definitions. This workflow describes the saved execution; no prediction was rerun during documentation preparation.

## Execution evidence

- [Tool and method records](https://github.com/boltzmannlabs/science-environments/blob/92466771de5cf403bf6d1eea2d39079a06b75dfb/environments/monoclonal_antibody_design/runs/task_008_egfr_scfv_design/run_002_esmfold_proteinmpnn_evaluation/inputs/execution_records/tool_details.json)
- [Recorded activity summary](logs/agent_scientist_log.md)
- [Execution summary](logs/execution_summary.md)
- [Artifact inventory](https://github.com/boltzmannlabs/science-environments/blob/92466771de5cf403bf6d1eea2d39079a06b75dfb/environments/monoclonal_antibody_design/runs/task_008_egfr_scfv_design/run_002_esmfold_proteinmpnn_evaluation/inputs/saved_artifacts.csv)
