# Monoclonal Antibody Design

Recorded monoclonal antibody tasks, scientific inputs, workflows, results and benchmark comparisons. Full descriptive task names appear under `tasks/`; other sections use stable IDs such as `TASK-001`.

```text
monoclonal_antibody_design/
├── tasks/TASK-001-her2-trastuzumab-interaction-optimization/task.md
├── config/tasks/TASK-001/<run-id>.json
├── runs/TASK-001/<run-id>/
│   ├── input_manifest.json
│   ├── workflow.md
│   ├── inputs/
│   │   ├── raw/
│   │   └── processed/
│   ├── code/
│   └── logs/
├── results/TASK-001/<run-id>/
├── benchmark/
│   ├── definitions/TASK-001/reference.md
│   ├── reference_data/<task-id>/
│   └── evaluation/TASK-001/comparisons/
├── scripts/
└── tests/
```

Input groups are included only when real files are available. `inputs/raw/` contains original scientific inputs; `inputs/processed/` contains final prepared inputs. Retained scripts and package directories stay in `code/`, and existing execution logs stay in `logs/`.

Compact configurations contain task/run IDs, model, subagent and token fields. Execution status is recorded with the results. The same run ID is used in its filename, run folder, result folder and benchmark references.

Start with the [tasks](tasks/README.md), [configurations](config/README.md), [runs](runs/README.md), [results](results/README.md) and [benchmarks](benchmark/README.md). The [specification](ENVIRONMENT_SPEC.md), [status](STATUS.md) and [model/tool guide](MODELS_AND_TOOLS.md) describe scope and dependencies.
