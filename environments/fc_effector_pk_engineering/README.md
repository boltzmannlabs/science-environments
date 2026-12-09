# Fc Effector, Isotype and PK Engineering

Environment for IgG Fc domain engineering: programmable Fc-gamma receptor selectivity (ADCC/ADCP), C1q/CDC tuning, complete Fc silencing, pH-dependent FcRn half-life extension, aglycosylated stabilization, and isotype selection.

```text
fc_effector_pk_engineering/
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
| [tasks](tasks/README.md) | Scientific objectives, inputs and acceptance criteria (9 tasks) |
| [config](config/README.md) | Concise task/run configuration profiles |
| [runs](runs/README.md) | Execution metadata, original settings, inputs, code and logs |
| [results](results/README.md) | Reports, candidate outputs, metrics and provenance |
| [src](src/README.md) | Reusable implementation |
| [scripts](scripts/README.md) | Shared automation scripts |
| [skills](skills/README.md) | Reusable agent instructions |
| [benchmark](benchmark/README.md) | Reference definitions, source data and comparisons (9 definitions) |
| [tests](tests/README.md) | Environment structural and contract validation |

Use the same task ID and run ID across configuration, execution records and results. [ENVIRONMENT_SPEC.md](ENVIRONMENT_SPEC.md) defines the contract; [STATUS.md](STATUS.md) describes scientific coverage; [MODELS_AND_TOOLS.md](MODELS_AND_TOOLS.md) describes dependencies.

## Task Catalogue (9 Tasks)

| Task | Scientific assignment | Benchmark |
|---|---|---|
| [task_001_fcrn_ph_dependent_half_life_extension](tasks/task_001_fcrn_ph_dependent_half_life_extension/task.md) | pH-Dependent FcRn Binding for Half-Life Extension (YTE / LS Benchmark) | [Reference](benchmark/definitions/task_001_fcrn_ph_dependent_half_life_extension/reference.md) |
| [task_002_fcgr3a_selective_adcc_enhancement](tasks/task_002_fcgr3a_selective_adcc_enhancement/task.md) | FcγRIIIA-Selective ADCC Enhancement Over FcγRIIB and FcγRIIIB | [Reference](benchmark/definitions/task_002_fcgr3a_selective_adcc_enhancement/reference.md) |
| [task_003_complete_fc_effector_silencing_panel](tasks/task_003_complete_fc_effector_silencing_panel/task.md) | Complete Fc Effector Silencing Benchmark (LALA, LALA-PG, STR) | [Reference](benchmark/definitions/task_003_complete_fc_effector_silencing_panel/reference.md) |
| [task_004_fcgpt_8_receptor_programmable_profile_design](tasks/task_004_fcgpt_8_receptor_programmable_profile_design/task.md) | FcGPT 8-Receptor Programmable Fc Profile Generation | [Reference](benchmark/definitions/task_004_fcgpt_8_receptor_programmable_profile_design/reference.md) |
| [task_005_c1q_cdc_complement_activation_engineering](tasks/task_005_c1q_cdc_complement_activation_engineering/task.md) | C1q Binding and Hexamerization-Driven CDC Engineering | [Reference](benchmark/definitions/task_005_c1q_cdc_complement_activation_engineering/reference.md) |
| [task_006_aglycosylated_fc_stability_and_receptor_retention](tasks/task_006_aglycosylated_fc_stability_and_receptor_retention/task.md) | Aglycosylated Fc Stabilization and Receptor-Engagement Engineering | [Reference](benchmark/definitions/task_006_aglycosylated_fc_stability_and_receptor_retention/reference.md) |
| [task_007_fc_allotype_robustness_assessment](tasks/task_007_fc_allotype_robustness_assessment/task.md) | FcγR Polymorphism Robustness (FcγRIIIA-158V/F and FcγRIIA-131H/R) | [Reference](benchmark/definitions/task_007_fc_allotype_robustness_assessment/reference.md) |
| [task_008_fc_thermostability_ch2_repair](tasks/task_008_fc_thermostability_ch2_repair/task.md) | CH2 Domain Thermostability Repair for Effector-Engineered Fc Variants | [Reference](benchmark/definitions/task_008_fc_thermostability_ch2_repair/reference.md) |
| [task_009_isotype_and_subclass_selection_audit](tasks/task_009_isotype_and_subclass_selection_audit/task.md) | IgG Subclass (IgG1/2/4) and Non-IgG Isotype (IgA/IgM) Selection Contract | [Reference](benchmark/definitions/task_009_isotype_and_subclass_selection_audit/reference.md) |
