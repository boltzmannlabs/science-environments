# Antibody Developability and Immunogenicity

Environment for monoclonal antibody biophysical developability prediction, PTM chemical-liability repair, humanization, and MHC-II immunogenicity de-risking.

```text
antibody_developability_immunogenicity/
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
| [tasks](tasks/README.md) | Scientific objectives, inputs and acceptance criteria (12 tasks) |
| [config](config/README.md) | Concise task/run configuration profiles |
| [runs](runs/README.md) | Execution metadata, original settings, inputs, code and logs |
| [results](results/README.md) | Reports, candidate outputs, metrics and provenance |
| [src](src/README.md) | Reusable implementation |
| [scripts](scripts/README.md) | Shared automation scripts |
| [skills](skills/README.md) | Reusable agent instructions |
| [benchmark](benchmark/README.md) | Reference definitions, source data and comparisons (12 definitions) |
| [tests](tests/README.md) | Environment structural and contract validation |

Use the same task ID and run ID across configuration, execution records and results. [ENVIRONMENT_SPEC.md](ENVIRONMENT_SPEC.md) defines the contract; [STATUS.md](STATUS.md) describes scientific coverage; [MODELS_AND_TOOLS.md](MODELS_AND_TOOLS.md) describes dependencies.

## Task Catalogue (12 Tasks)

| Task | Scientific assignment | Benchmark |
|---|---|---|
| [task_001_gdpa1_blinded_developability_panel](tasks/task_001_gdpa1_blinded_developability_panel/task.md) | Ginkgo GDPa1 / AbDev Blinded Multi-Endpoint Developability Benchmark | [Reference](benchmark/definitions/task_001_gdpa1_blinded_developability_panel/reference.md) |
| [task_002_jain2017_clinical_137_biophysical_profiling](tasks/task_002_jain2017_clinical_137_biophysical_profiling/task.md) | Jain et al. (2017) 137 Clinical-Stage mAb Biophysical Risk Profiling | [Reference](benchmark/definitions/task_002_jain2017_clinical_137_biophysical_profiling/reference.md) |
| [task_003_flab2_thermostability_tm_prediction](tasks/task_003_flab2_thermostability_tm_prediction/task.md) | FLAb2 Antibody Thermostability (Tm) Prediction Benchmark | [Reference](benchmark/definitions/task_003_flab2_thermostability_tm_prediction/reference.md) |
| [task_004_flab2_expression_titer_prediction](tasks/task_004_flab2_expression_titer_prediction/task.md) | FLAb2 Multi-Study Antibody Expression Titer Prediction | [Reference](benchmark/definitions/task_004_flab2_expression_titer_prediction/reference.md) |
| [task_005_ac_sins_self_association_and_viscosity_screening](tasks/task_005_ac_sins_self_association_and_viscosity_screening/task.md) | AC-SINS Self-Association and High-Concentration Viscosity Screening | [Reference](benchmark/definitions/task_005_ac_sins_self_association_and_viscosity_screening/reference.md) |
| [task_006_hic_hydrophobicity_and_surface_patch_optimization](tasks/task_006_hic_hydrophobicity_and_surface_patch_optimization/task.md) | HIC Hydrophobicity Prediction and Surface Patch Repair | [Reference](benchmark/definitions/task_006_hic_hydrophobicity_and_surface_patch_optimization/reference.md) |
| [task_007_psr_polyreactivity_and_offtarget_risk_prediction](tasks/task_007_psr_polyreactivity_and_offtarget_risk_prediction/task.md) | Polyreactivity (PSR / BVP / ELISA) Non-Specificity Prediction | [Reference](benchmark/definitions/task_007_psr_polyreactivity_and_offtarget_risk_prediction/reference.md) |
| [task_008_ptm_chemical_liability_repair](tasks/task_008_ptm_chemical_liability_repair/task.md) | Structure-Aware PTM Chemical Liability Scanning and Repair | [Reference](benchmark/definitions/task_008_ptm_chemical_liability_repair/reference.md) |
| [task_009_mab_humanization_framework_grafting](tasks/task_009_mab_humanization_framework_grafting/task.md) | Antibody Humanization and Framework Grafting with Binding Retention | [Reference](benchmark/definitions/task_009_mab_humanization_framework_grafting/reference.md) |
| [task_010_mhc2_tcell_epitope_deimmunization](tasks/task_010_mhc2_tcell_epitope_deimmunization/task.md) | MHC-II T-Cell Epitope Prediction and De-Immunization Screening | [Reference](benchmark/definitions/task_010_mhc2_tcell_epitope_deimmunization/reference.md) |
| [task_011_nonspecific_clearance_and_pk_flagging](tasks/task_011_nonspecific_clearance_and_pk_flagging/task.md) | Non-Specific Clearance and Pharmacokinetic (PK) Liability Flagging | [Reference](benchmark/definitions/task_011_nonspecific_clearance_and_pk_flagging/reference.md) |
| [task_012_multi_liability_pareto_redesign](tasks/task_012_multi_liability_pareto_redesign/task.md) | Multi-Liability Pareto Developability Redesign with Binding Retention | [Reference](benchmark/definitions/task_012_multi_liability_pareto_redesign/reference.md) |
