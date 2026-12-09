# Viral Escape, Breadth and Neutralization Engineering

Environment for broadly neutralizing antibody (bnAb) and nanobody engineering: viral escape prediction, DMS-guided escape-resilient CDR optimization, multi-variant breadth ranking, conserved recessed-epitope VHH targeting, and pan-serotype/ortholog cross-reactivity.

```text
viral_escape_breadth_neutralization/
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
| [task_001_sarscov2_dms_escape_prediction_benchmark](tasks/task_001_sarscov2_dms_escape_prediction_benchmark/task.md) | SARS-CoV-2 RBD Deep Mutational Scanning (DMS) Escape Prediction | [Reference](benchmark/definitions/task_001_sarscov2_dms_escape_prediction_benchmark/reference.md) |
| [task_002_evescape_guided_preemptive_cdr_hardening](tasks/task_002_evescape_guided_preemptive_cdr_hardening/task.md) | EVEscape-Guided Preemptive Escape-Resilient CDR Redesign | [Reference](benchmark/definitions/task_002_evescape_guided_preemptive_cdr_hardening/reference.md) |
| [task_003_omicron_lineage_breadth_ranking_mab_and_vhh](tasks/task_003_omicron_lineage_breadth_ranking_mab_and_vhh/task.md) | SARS-CoV-2 Multi-Variant Breadth Ranking (Wuhan through Omicron/JN.1) | [Reference](benchmark/definitions/task_003_omicron_lineage_breadth_ranking_mab_and_vhh/reference.md) |
| [task_004_influenza_ha_stem_broadly_neutralizing_design](tasks/task_004_influenza_ha_stem_broadly_neutralizing_design/task.md) | Influenza HA Stem Group 1 + Group 2 Broadly Neutralizing Design | [Reference](benchmark/definitions/task_004_influenza_ha_stem_broadly_neutralizing_design/reference.md) |
| [task_005_hiv_gp120_cd4bs_conserved_epitope_vhh_design](tasks/task_005_hiv_gp120_cd4bs_conserved_epitope_vhh_design/task.md) | HIV-1 gp120 CD4-Binding-Site Conserved Epitope VHH Design | [Reference](benchmark/definitions/task_005_hiv_gp120_cd4bs_conserved_epitope_vhh_design/reference.md) |
| [task_006_denv_pan_serotype_ediii_breadth_optimization](tasks/task_006_denv_pan_serotype_ediii_breadth_optimization/task.md) | Dengue Virus (DENV1–4) Pan-Serotype EDIII Breadth Optimization | [Reference](benchmark/definitions/task_006_denv_pan_serotype_ediii_breadth_optimization/reference.md) |
| [task_007_cocktail_and_biparatopic_escape_barrier_selection](tasks/task_007_cocktail_and_biparatopic_escape_barrier_selection/task.md) | Antibody Cocktail and Biparatopic Escape-Barrier Selection | [Reference](benchmark/definitions/task_007_cocktail_and_biparatopic_escape_barrier_selection/reference.md) |
| [task_008_viral_fitness_cost_vs_escape_risk_scoring](tasks/task_008_viral_fitness_cost_vs_escape_risk_scoring/task.md) | Viral Fitness Cost vs. Antibody Escape Risk Integration | [Reference](benchmark/definitions/task_008_viral_fitness_cost_vs_escape_risk_scoring/reference.md) |
| [task_009_ortholog_and_cross_species_breadth_panel](tasks/task_009_ortholog_and_cross_species_breadth_panel/task.md) | Species Cross-Reactivity Engineering (Human / Cyno / Mouse Orthologs) | [Reference](benchmark/definitions/task_009_ortholog_and_cross_species_breadth_panel/reference.md) |
