# Nanobody Therapeutic Engineering

Environment structure for nanobody therapeutic engineering tasks, organized by task and run.

```text
nanobody_therapeutic_engineering/
├── README.md
├── ENVIRONMENT_SPEC.md
├── STATUS.md
├── MODELS_AND_TOOLS.md
├── tasks/<task_id>/task.md
├── config/tasks/<task_id>/<run_id>.json
├── runs/<task_id>/<run_id>/
├── results/<task_id>/<run_id>/
├── src/
├── scripts/
├── skills/
├── benchmark/
│   ├── definitions/<task_id>/reference.md
│   ├── reference_data/<task_id>/
│   └── evaluation/<task_id>/cross_run/
└── tests/
```

| Folder | Purpose |
|---|---|
| [tasks](tasks/README.md) | Scientific objectives, inputs and acceptance criteria (13 tasks) |
| [config](config/README.md) | Concise task/run configuration profiles |
| [runs](runs/README.md) | Execution metadata, original settings, inputs, code and logs |
| [results](results/README.md) | Reports, candidate outputs, metrics and provenance |
| [src](src/README.md) | Reusable implementation |
| [scripts](scripts/README.md) | Shared automation scripts |
| [skills](skills/README.md) | Reusable agent instructions |
| [benchmark](benchmark/README.md) | Reference definitions, source data and comparisons (13 definitions) |
| [tests](tests/README.md) | Environment structural and contract validation |

Use the same task ID and run ID across configuration, execution records and results. [ENVIRONMENT_SPEC.md](ENVIRONMENT_SPEC.md) defines the contract; [STATUS.md](STATUS.md) describes scientific coverage; [MODELS_AND_TOOLS.md](MODELS_AND_TOOLS.md) describes dependencies.

## Task Catalogue (13 Tasks)

| Task | Scientific assignment | Benchmark |
|---|---|---|
| [task_001_tnp_developability_profiling_panel](tasks/task_001_tnp_developability_profiling_panel/task.md) | Therapeutic Nanobody Profiler (TNP) developability profiling of a VHH panel | [Reference](benchmark/definitions/task_001_tnp_developability_profiling_panel/reference.md) |
| [task_002_fr2_aggregation_liability_assessment](tasks/task_002_fr2_aggregation_liability_assessment/task.md) | FR2-region aggregation-liability assessment and ranking | [Reference](benchmark/definitions/task_002_fr2_aggregation_liability_assessment/reference.md) |
| [task_003_cdr3_conformation_classification](tasks/task_003_cdr3_conformation_classification/task.md) | CDR3 conformation (compact versus extended) classification and developability linkage | [Reference](benchmark/definitions/task_003_cdr3_conformation_classification/reference.md) |
| [task_004_vhh_humanization_immunogenicity_screening](tasks/task_004_vhh_humanization_immunogenicity_screening/task.md) | VHH humanization with humanness and immunogenicity-risk screening | [Reference](benchmark/definitions/task_004_vhh_humanization_immunogenicity_screening/reference.md) |
| [task_005_hle_fusion_candidate_evaluation](tasks/task_005_hle_fusion_candidate_evaluation/task.md) | Half-life-extension fusion candidate evaluation (in silico) | [Reference](benchmark/definitions/task_005_hle_fusion_candidate_evaluation/reference.md) |
| [task_006_nanobody_thermostability_mutation_benchmark](tasks/task_006_nanobody_thermostability_mutation_benchmark/task.md) | Nanobody thermostability mutation effect prediction benchmark | [Reference](benchmark/definitions/task_006_nanobody_thermostability_mutation_benchmark/reference.md) |
| [task_007_nanobody_polyreactivity_prediction](tasks/task_007_nanobody_polyreactivity_prediction/task.md) | Nanobody polyreactivity prediction from sequence and structure | [Reference](benchmark/definitions/task_007_nanobody_polyreactivity_prediction/reference.md) |
| [task_008_nanobody_epitope_binning_by_clustering](tasks/task_008_nanobody_epitope_binning_by_clustering/task.md) | Nanobody epitope binning using sequence, structural and ML similarity measures | [Reference](benchmark/definitions/task_008_nanobody_epitope_binning_by_clustering/reference.md) |
| [task_009_nanobody_humanization_nativeness_scoring](tasks/task_009_nanobody_humanization_nativeness_scoring/task.md) | Nanobody nativeness scoring for hit selection and humanization | [Reference](benchmark/definitions/task_009_nanobody_humanization_nativeness_scoring/reference.md) |
| [task_010_nanobody_affinity_regression_prediction](tasks/task_010_nanobody_affinity_regression_prediction/task.md) | Nanobody affinity regression prediction from sequence (Spearman/R2/RMSE/MAE) | [Reference](benchmark/definitions/task_010_nanobody_affinity_regression_prediction/reference.md) |
| [task_011_nanobody_paratope_prediction_benchmark](tasks/task_011_nanobody_paratope_prediction_benchmark/task.md) | Nanobody paratope prediction from sequence (token-level binary classification) | [Reference](benchmark/definitions/task_011_nanobody_paratope_prediction_benchmark/reference.md) |
| [task_012_vhh_humanization_dynamics_stability_benchmark](tasks/task_012_vhh_humanization_dynamics_stability_benchmark/task.md) | VHH humanization impact on dynamics and stability (MD-based assessment) | [Reference](benchmark/definitions/task_012_vhh_humanization_dynamics_stability_benchmark/reference.md) |
| [task_013_intracellular_nanobody_stability_engineering](tasks/task_013_intracellular_nanobody_stability_engineering/task.md) | Intracellular nanobody stability engineering for the reducing cytoplasmic environment | [Reference](benchmark/definitions/task_013_intracellular_nanobody_stability_engineering/reference.md) |
