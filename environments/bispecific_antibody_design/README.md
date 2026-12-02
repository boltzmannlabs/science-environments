# Bispecific Antibody Design

Environment for bispecific antibody design, architecture optimization, chain pairing and computational evaluation.

```text
bispecific_antibody_design/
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
│   ├── reference_data/published_metrics.csv
│   └── evaluation/<task_id>/<run_id>/
└── tests/
```

| Folder | Purpose |
|---|---|
| [tasks](tasks/README.md) | Scientific objectives, molecular inputs, constraints and required outputs |
| [config](config/README.md) | Concise task/run profiles linked to resolved scientific settings |
| [runs](runs/README.md) | Execution metadata, input manifests, code, original settings and logs |
| [results](results/README.md) | Candidate sequences, structures, measurements, reports and provenance |
| [src](src/README.md) | Reusable scientific implementation |
| [scripts](scripts/README.md) | Shared preparation, execution and analysis utilities |
| [skills](skills/README.md) | Reusable agent instructions and supporting resources |
| [benchmark](benchmark/README.md) | Published computational references, source data and comparisons |
| [tests](tests/README.md) | Environment validation and scientific tests |

Use matching task/run IDs across configuration, execution records, results and evaluation. The tree defines the layout; run-specific files are created during actual executions. [ENVIRONMENT_SPEC.md](ENVIRONMENT_SPEC.md) defines the scientific contract, [STATUS.md](STATUS.md) records current coverage, and [MODELS_AND_TOOLS.md](MODELS_AND_TOOLS.md) describes method selection.

Follow the [contribution guide](../../CONTRIBUTING.md) for artifact naming and provenance.
