# CAR-T and CAR-NK Extracellular Binder Design

Environment for chimeric antigen receptor (CAR) extracellular binder engineering: scFv vs. VHH aggregation and tonic-signaling risk mitigation, rational affinity detuning for antigen-density selectivity, scFv linker stabilization, epitope membrane-distance/hinge matching, and tandem VHH-CAR geometry.

```text
car_t_binder_design/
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
| [tasks](tasks/README.md) | Scientific objectives, inputs and acceptance criteria (7 tasks) |
| [config](config/README.md) | Concise task/run configuration profiles |
| [runs](runs/README.md) | Execution metadata, original settings, inputs, code and logs |
| [results](results/README.md) | Reports, candidate outputs, metrics and provenance |
| [src](src/README.md) | Reusable implementation |
| [scripts](scripts/README.md) | Shared automation scripts |
| [skills](skills/README.md) | Reusable agent instructions |
| [benchmark](benchmark/README.md) | Reference definitions, source data and comparisons (7 definitions) |
| [tests](tests/README.md) | Environment structural and contract validation |

Use the same task ID and run ID across configuration, execution records and results. [ENVIRONMENT_SPEC.md](ENVIRONMENT_SPEC.md) defines the contract; [STATUS.md](STATUS.md) describes scientific coverage; [MODELS_AND_TOOLS.md](MODELS_AND_TOOLS.md) describes dependencies.

## Task Catalogue (7 Tasks)

| Task | Scientific assignment | Benchmark |
|---|---|---|
| [task_001_scfv_vs_vhh_car_aggregation_and_tonic_risk](tasks/task_001_scfv_vs_vhh_car_aggregation_and_tonic_risk/task.md) | scFv vs. VHH CAR-T Surface Aggregation and Tonic-Signaling Risk Screening | [Reference](benchmark/definitions/task_001_scfv_vs_vhh_car_aggregation_and_tonic_risk/reference.md) |
| [task_002_car_affinity_detuning_for_antigen_density_selectivity](tasks/task_002_car_affinity_detuning_for_antigen_density_selectivity/task.md) | Rational CAR Binder Affinity Detuning for Antigen-Density Selectivity | [Reference](benchmark/definitions/task_002_car_affinity_detuning_for_antigen_density_selectivity/reference.md) |
| [task_003_scfv_linker_and_framework_stabilization_for_car](tasks/task_003_scfv_linker_and_framework_stabilization_for_car/task.md) | scFv VH–VL Linker and Framework Stabilization Against Domain Swapping | [Reference](benchmark/definitions/task_003_scfv_linker_and_framework_stabilization_for_car/reference.md) |
| [task_004_epitope_membrane_distance_and_hinge_matching](tasks/task_004_epitope_membrane_distance_and_hinge_matching/task.md) | Epitope Membrane-Proximity and CAR Hinge/Spacer Geometry Matching | [Reference](benchmark/definitions/task_004_epitope_membrane_distance_and_hinge_matching/reference.md) |
| [task_005_tandem_vhh_car_orientation_and_linker_design](tasks/task_005_tandem_vhh_car_orientation_and_linker_design/task.md) | Tandem Dual-Targeting VHH-CAR Domain Order and Linker Engineering | [Reference](benchmark/definitions/task_005_tandem_vhh_car_orientation_and_linker_design/reference.md) |
| [task_006_car_vhh_humanization_without_tonic_gain](tasks/task_006_car_vhh_humanization_without_tonic_gain/task.md) | Camelid VHH-CAR Humanization Without Inducing Surface Aggregation or Tonic Signaling | [Reference](benchmark/definitions/task_006_car_vhh_humanization_without_tonic_gain/reference.md) |
| [task_007_car_binder_kinetics_ka_kd_ranking](tasks/task_007_car_binder_kinetics_ka_kd_ranking/task.md) | CAR Binder Kinetic (k_a / k_d) and Functional-Threshold Ranking | [Reference](benchmark/definitions/task_007_car_binder_kinetics_ka_kd_ranking/reference.md) |
