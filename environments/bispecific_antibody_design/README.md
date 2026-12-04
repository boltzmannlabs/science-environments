# Bispecific Antibody Design

Environment for bispecific antibody design, architecture optimization, chain pairing and computational evaluation.

```text
bispecific_antibody_design/
├── README.md
├── ENVIRONMENT_SPEC.md
├── STATUS.md
├── MODELS_AND_TOOLS.md
├── tasks/<task-name>/task.md
├── config/tasks/<task-name>/<RUN-ID>.json
├── runs/<task-name>/<RUN-ID>/
├── results/<task-name>/<RUN-ID>/
├── src/
├── scripts/
├── skills/
├── benchmark/
│   ├── definitions/<task-name>/reference.md
│   ├── reference_data/published_metrics.csv
│   └── evaluation/<task-name>/<RUN-ID>/
└── tests/
```

| Folder | Purpose |
|---|---|
| [tasks](tasks/README.md) | Scientific objectives, molecular inputs, constraints and required outputs |
| [config](config/README.md) | Task/run profiles; exact resolved settings remain with each run |
| [runs](runs/README.md) | Execution metadata, input manifests, code, original settings and logs |
| [results](results/README.md) | Candidate sequences, structures, measurements, reports and provenance |
| [src](src/README.md) | Reusable scientific implementation |
| [scripts](scripts/README.md) | Shared preparation, execution and analysis utilities |
| [skills](skills/README.md) | Reusable agent instructions and supporting resources |
| [benchmark](benchmark/README.md) | Published computational references, source data and comparisons |
| [tests](tests/README.md) | Environment validation and scientific tests |

Use the same full task name, including its task number, across task directories, configuration task folders, runs, results and benchmark folders. For example, `<task-name>` is `TASK-001-tnf-il23-tandem-vhh-design` in every path above. Records retain the associated stable task ID (`TASK-001`–`TASK-005`) and run ID for traceability. The tree defines the layout; run-specific files are created during actual executions. [ENVIRONMENT_SPEC.md](ENVIRONMENT_SPEC.md) defines the scientific contract, [STATUS.md](STATUS.md) records current coverage, and [MODELS_AND_TOOLS.md](MODELS_AND_TOOLS.md) describes method selection.

Follow the [contribution guide](../../CONTRIBUTING.md) for artifact naming and provenance.

Run the portable [documentation validator](scripts/validate_specification.py) from the repository root:

```bash
python environments/bispecific_antibody_design/scripts/validate_specification.py
```
