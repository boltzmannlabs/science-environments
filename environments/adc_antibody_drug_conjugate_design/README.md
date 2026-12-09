# Antibody-Drug and Nanobody-Drug Conjugate Design

Environment for Antibody-Drug Conjugate (ADC) and Nanobody-Drug Conjugate (NDC) engineering: site-specific conjugation site selection (THIOMAB / enzymatic tags), DAR vs. hydrophobicity/aggregation optimization, linker-payload matching, ADCdb ranking, and Fc-effector vs. silencing pairing.

```text
adc_antibody_drug_conjugate_design/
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
| [tasks](tasks/README.md) | Scientific objectives, inputs and acceptance criteria (8 tasks) |
| [config](config/README.md) | Concise task/run configuration profiles |
| [runs](runs/README.md) | Execution metadata, original settings, inputs, code and logs |
| [results](results/README.md) | Reports, candidate outputs, metrics and provenance |
| [src](src/README.md) | Reusable implementation |
| [scripts](scripts/README.md) | Shared automation scripts |
| [skills](skills/README.md) | Reusable agent instructions |
| [benchmark](benchmark/README.md) | Reference definitions, source data and comparisons (8 definitions) |
| [tests](tests/README.md) | Environment structural and contract validation |

Use the same task ID and run ID across configuration, execution records and results. [ENVIRONMENT_SPEC.md](ENVIRONMENT_SPEC.md) defines the contract; [STATUS.md](STATUS.md) describes scientific coverage; [MODELS_AND_TOOLS.md](MODELS_AND_TOOLS.md) describes dependencies.

## Task Catalogue (8 Tasks)

| Task | Scientific assignment | Benchmark |
|---|---|---|
| [task_001_thiomab_cysteine_site_selection](tasks/task_001_thiomab_cysteine_site_selection/task.md) | THIOMAB Site-Specific Engineered Cysteine Selection | [Reference](benchmark/definitions/task_001_thiomab_cysteine_site_selection/reference.md) |
| [task_002_high_dar_hydrophobicity_patch_mitigation](tasks/task_002_high_dar_hydrophobicity_patch_mitigation/task.md) | High-DAR (DAR 4 vs. DAR 8) Hydrophobicity and Aggregation Mitigation | [Reference](benchmark/definitions/task_002_high_dar_hydrophobicity_patch_mitigation/reference.md) |
| [task_003_adcdb_therapeutic_index_ranking](tasks/task_003_adcdb_therapeutic_index_ranking/task.md) | ADCdb Multi-Component Potency and Therapeutic-Index Ranking | [Reference](benchmark/definitions/task_003_adcdb_therapeutic_index_ranking/reference.md) |
| [task_004_enzymatic_conjugation_tag_placement](tasks/task_004_enzymatic_conjugation_tag_placement/task.md) | Enzymatic Conjugation Tag and Site Placement (Sortase A / mTGase / AJICAP) | [Reference](benchmark/definitions/task_004_enzymatic_conjugation_tag_placement/reference.md) |
| [task_005_cleavable_vs_noncleavable_linker_matching](tasks/task_005_cleavable_vs_noncleavable_linker_matching/task.md) | Cleavable vs. Non-Cleavable Linker and Payload Compatibility Audit | [Reference](benchmark/definitions/task_005_cleavable_vs_noncleavable_linker_matching/reference.md) |
| [task_006_adc_fc_silencing_vs_effector_selection](tasks/task_006_adc_fc_silencing_vs_effector_selection/task.md) | ADC Fc-Silencing vs. Fc-Effector Tuning Decision and Structural Audit | [Reference](benchmark/definitions/task_006_adc_fc_silencing_vs_effector_selection/reference.md) |
| [task_007_nanobody_drug_conjugate_site_engineering](tasks/task_007_nanobody_drug_conjugate_site_engineering/task.md) | Nanobody-Drug Conjugate (NDC) Site Selection and Paratope Protection | [Reference](benchmark/definitions/task_007_nanobody_drug_conjugate_site_engineering/reference.md) |
| [task_008_adc_aggregation_and_clearance_risk_audit](tasks/task_008_adc_aggregation_and_clearance_risk_audit/task.md) | Conjugated vs. Naked Antibody Developability and Aggregation Risk Audit | [Reference](benchmark/definitions/task_008_adc_aggregation_and_clearance_risk_audit/reference.md) |
