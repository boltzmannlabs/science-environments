# Nanobody Bispecific Design

Environment structure for nanobody bispecific design tasks, organized by task and run.

```text
nanobody_bispecific_design/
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
| [tasks](tasks/README.md) | Scientific objectives, inputs and acceptance criteria (11 tasks) |
| [config](config/README.md) | Concise task/run configuration profiles |
| [runs](runs/README.md) | Execution metadata, original settings, inputs, code and logs |
| [results](results/README.md) | Reports, candidate outputs, metrics and provenance |
| [src](src/README.md) | Reusable implementation |
| [scripts](scripts/README.md) | Shared automation scripts |
| [skills](skills/README.md) | Reusable agent instructions |
| [benchmark](benchmark/README.md) | Reference definitions, source data and comparisons (11 definitions) |
| [tests](tests/README.md) | Environment structural and contract validation |

Use the same task ID and run ID across configuration, execution records and results. [ENVIRONMENT_SPEC.md](ENVIRONMENT_SPEC.md) defines the contract; [STATUS.md](STATUS.md) describes scientific coverage; [MODELS_AND_TOOLS.md](MODELS_AND_TOOLS.md) describes dependencies.

## Task Catalogue (11 Tasks)

| Task | Scientific assignment | Benchmark |
|---|---|---|
| [task_001_tandem_vhh_domain_order_linker_design](tasks/task_001_tandem_vhh_domain_order_linker_design/task.md) | Tandem VHH domain order and linker design for a two-target construct | [Reference](benchmark/definitions/task_001_tandem_vhh_domain_order_linker_design/reference.md) |
| [task_002_egfr_7d12_ega1_tandem_vhh_crosslinking](tasks/task_002_egfr_7d12_ega1_tandem_vhh_crosslinking/task.md) | EGFR 7D12 x EGA1 tandem VHH design with dual-epitope cross-linking geometry | [Reference](benchmark/definitions/task_002_egfr_7d12_ega1_tandem_vhh_crosslinking/reference.md) |
| [task_003_vhh_fc_dual_arm_igg_like_construct](tasks/task_003_vhh_fc_dual_arm_igg_like_construct/task.md) | VHH-Fc dual-arm IgG-like bispecific construct design | [Reference](benchmark/definitions/task_003_vhh_fc_dual_arm_igg_like_construct/reference.md) |
| [task_004_albumin_extended_bispecific_nanobody](tasks/task_004_albumin_extended_bispecific_nanobody/task.md) | Albumin-binding-arm bispecific nanobody for half-life extension | [Reference](benchmark/definitions/task_004_albumin_extended_bispecific_nanobody/reference.md) |
| [task_005_multi_interface_format_comparison](tasks/task_005_multi_interface_format_comparison/task.md) | Same target pair across multiple nanobody formats (joint multi-interface design) | [Reference](benchmark/definitions/task_005_multi_interface_format_comparison/reference.md) |
| [task_006_tetravalent_bispecific_nanobody_igg](tasks/task_006_tetravalent_bispecific_nanobody_igg/task.md) | Tetravalent bispecific nanobody-based IgG design for biparatopic engagement | [Reference](benchmark/definitions/task_006_tetravalent_bispecific_nanobody_igg/reference.md) |
| [task_007_noncanonical_amino_acid_bispecific_nanobody](tasks/task_007_noncanonical_amino_acid_bispecific_nanobody/task.md) | Noncanonical amino acid-aided bispecific nanobody design with oxime ligation | [Reference](benchmark/definitions/task_007_noncanonical_amino_acid_bispecific_nanobody/reference.md) |
| [task_008_vhh_fc_developability_prediction](tasks/task_008_vhh_fc_developability_prediction/task.md) | VHH-Fc developability prediction from large-scale IgG cross-format training | [Reference](benchmark/definitions/task_008_vhh_fc_developability_prediction/reference.md) |
| [task_009_multiformat_bispecific_nanobody_design_benchmark](tasks/task_009_multiformat_bispecific_nanobody_design_benchmark/task.md) | Multi-format bispecific nanobody design benchmark (tandem VHH, diabody, CODV) | [Reference](benchmark/definitions/task_009_multiformat_bispecific_nanobody_design_benchmark/reference.md) |
| [task_010_biparatopic_nanobody_single_antigen_engagement](tasks/task_010_biparatopic_nanobody_single_antigen_engagement/task.md) | Biparatopic nanobody design for simultaneous single-antigen engagement | [Reference](benchmark/definitions/task_010_biparatopic_nanobody_single_antigen_engagement/reference.md) |
| [task_011_nanobody_tcell_engager_format_screening](tasks/task_011_nanobody_tcell_engager_format_screening/task.md) | Nanobody-based T-cell engager format screening (VHH-CD3 constructs) | [Reference](benchmark/definitions/task_011_nanobody_tcell_engager_format_screening/reference.md) |
