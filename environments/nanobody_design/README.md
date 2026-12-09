# Nanobody Design

Environment structure for nanobody design tasks, organized by task and run.

```text
nanobody_design/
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
| [tasks](tasks/README.md) | Scientific objectives, inputs and acceptance criteria (17 tasks) |
| [config](config/README.md) | Concise task/run configuration profiles |
| [runs](runs/README.md) | Execution metadata, original settings, inputs, code and logs |
| [results](results/README.md) | Reports, candidate outputs, metrics and provenance |
| [src](src/README.md) | Reusable implementation |
| [scripts](scripts/README.md) | Shared automation scripts |
| [skills](skills/README.md) | Reusable agent instructions |
| [benchmark](benchmark/README.md) | Reference definitions, source data and comparisons (17 definitions) |
| [tests](tests/README.md) | Environment structural and contract validation |

Use the same task ID and run ID across configuration, execution records and results. [ENVIRONMENT_SPEC.md](ENVIRONMENT_SPEC.md) defines the contract; [STATUS.md](STATUS.md) describes scientific coverage; [MODELS_AND_TOOLS.md](MODELS_AND_TOOLS.md) describes dependencies.

## Task Catalogue (17 Tasks)

| Task | Scientific assignment | Benchmark |
|---|---|---|
| [task_001_rsv_site3_epitope_targeted_vhh_design](tasks/task_001_rsv_site3_epitope_targeted_vhh_design/task.md) | RSV fusion site III epitope-targeted de novo VHH design | [Reference](benchmark/definitions/task_001_rsv_site3_epitope_targeted_vhh_design/reference.md) |
| [task_002_influenza_ha_epitope_targeted_vhh_design](tasks/task_002_influenza_ha_epitope_targeted_vhh_design/task.md) | Influenza HA stem epitope-targeted VHH design with cross-target specificity comparison | [Reference](benchmark/definitions/task_002_influenza_ha_epitope_targeted_vhh_design/reference.md) |
| [task_003_cdrh3_fixed_framework_de_novo_redesign](tasks/task_003_cdrh3_fixed_framework_de_novo_redesign/task.md) | Fixed-framework CDRH3 de novo redesign against a declared epitope | [Reference](benchmark/definitions/task_003_cdrh3_fixed_framework_de_novo_redesign/reference.md) |
| [task_004_reference_vhh_affinity_maturation](tasks/task_004_reference_vhh_affinity_maturation/task.md) | Reference VHH affinity maturation with matched controls | [Reference](benchmark/definitions/task_004_reference_vhh_affinity_maturation/reference.md) |
| [task_005_epitope_conditioned_cdrh3_grafting](tasks/task_005_epitope_conditioned_cdrh3_grafting/task.md) | Epitope-conditioned CDRH3 grafting into a fixed humanized framework | [Reference](benchmark/definitions/task_005_epitope_conditioned_cdrh3_grafting/reference.md) |
| [task_006_nanobody_binding_ranking_panel](tasks/task_006_nanobody_binding_ranking_panel/task.md) | Nanobody binding-affinity ranking on a released panel | [Reference](benchmark/definitions/task_006_nanobody_binding_ranking_panel/reference.md) |
| [task_007_proteinmpnn_cdr_inverse_folding_benchmark](tasks/task_007_proteinmpnn_cdr_inverse_folding_benchmark/task.md) | ProteinMPNN CDR inverse folding recovery benchmark on VHH panel | [Reference](benchmark/definitions/task_007_proteinmpnn_cdr_inverse_folding_benchmark/reference.md) |
| [task_008_viral_antigen_nanobody_epitope_prediction](tasks/task_008_viral_antigen_nanobody_epitope_prediction/task.md) | Viral antigen-nanobody epitope prediction benchmark (Boltz-2, Chai-1, AlphaFold3) | [Reference](benchmark/definitions/task_008_viral_antigen_nanobody_epitope_prediction/reference.md) |
| [task_009_vhh_nanobody_type_classification](tasks/task_009_vhh_nanobody_type_classification/task.md) | Nanobody type classification (VHH vs VNAR vs synthetic sdAb) with language model embeddings | [Reference](benchmark/definitions/task_009_vhh_nanobody_type_classification/reference.md) |
| [task_010_nanobody_thermostability_prediction](tasks/task_010_nanobody_thermostability_prediction/task.md) | Nanobody melting temperature (Tm) prediction from sequence | [Reference](benchmark/definitions/task_010_nanobody_thermostability_prediction/reference.md) |
| [task_011_competitive_nanobody_candidate_ranking_benchmark](tasks/task_011_competitive_nanobody_candidate_ranking_benchmark/task.md) | Competitive nanobody candidate ranking benchmark (13 tasks, 12 targets) | [Reference](benchmark/definitions/task_011_competitive_nanobody_candidate_ranking_benchmark/reference.md) |
| [task_012_vhh_bench_cdr3_conformation_complex_prediction](tasks/task_012_vhh_bench_cdr3_conformation_complex_prediction/task.md) | VHH-Bench: nanobody-antigen complex prediction across CDR3 conformations | [Reference](benchmark/definitions/task_012_vhh_bench_cdr3_conformation_complex_prediction/reference.md) |
| [task_013_interface_confidence_selection_nanobody_design](tasks/task_013_interface_confidence_selection_nanobody_design/task.md) | Interface confidence as a selection criterion for computational nanobody design | [Reference](benchmark/definitions/task_013_interface_confidence_selection_nanobody_design/reference.md) |
| [task_014_ml_guided_nanobody_affinity_maturation_from_sorting_data](tasks/task_014_ml_guided_nanobody_affinity_maturation_from_sorting_data/task.md) | ML-guided nanobody affinity maturation from yeast-display sorting data | [Reference](benchmark/definitions/task_014_ml_guided_nanobody_affinity_maturation_from_sorting_data/reference.md) |
| [task_015_vhh_deep_mutational_engineering_cross_reactivity](tasks/task_015_vhh_deep_mutational_engineering_cross_reactivity/task.md) | Deep mutational engineering benchmark for nanobody affinity maturation and cross-reactivity | [Reference](benchmark/definitions/task_015_vhh_deep_mutational_engineering_cross_reactivity/reference.md) |
| [task_016_intrabody_conversion_pipeline_benchmark](tasks/task_016_intrabody_conversion_pipeline_benchmark/task.md) | AI-assisted antibody-to-intrabody conversion pipeline benchmark | [Reference](benchmark/definitions/task_016_intrabody_conversion_pipeline_benchmark/reference.md) |
| [task_017_generative_cdr3_nanobody_design_epitope_landscape](tasks/task_017_generative_cdr3_nanobody_design_epitope_landscape/task.md) | Deep generative CDR3 nanobody design with epitope landscape profiling | [Reference](benchmark/definitions/task_017_generative_cdr3_nanobody_design_epitope_landscape/reference.md) |
