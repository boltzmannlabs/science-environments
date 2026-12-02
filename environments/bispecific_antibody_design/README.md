# Bispecific Antibody Design

Environment for bispecific antibody design, architecture optimization, chain pairing and computational evaluation.

```text
bispecific_antibody_design/
├── README.md
├── ENVIRONMENT_SPEC.md
├── STATUS.md
├── MODELS_AND_TOOLS.md
├── tasks/<TASK-ID>-<slug>/task.md
├── config/tasks/<TASK-ID>.json
├── runs/<TASK-ID>/<RUN-ID>/
├── results/<TASK-ID>/<RUN-ID>/
├── src/
├── scripts/
├── skills/
├── benchmark/
│   ├── definitions/<BENCHMARK-ID>/reference.md
│   ├── reference_data/published_metrics.csv
│   └── evaluation/<TASK-ID>/<RUN-ID>/
└── tests/
```

| Folder | Purpose |
|---|---|
| [tasks](tasks/README.md) | Scientific objectives, molecular inputs, constraints and required outputs |
| [config](config/README.md) | Reusable task profiles; exact resolved settings remain with each run |
| [runs](runs/README.md) | Execution metadata, input manifests, code, original settings and logs |
| [results](results/README.md) | Candidate sequences, structures, measurements, reports and provenance |
| [src](src/README.md) | Reusable scientific implementation |
| [scripts](scripts/README.md) | Shared preparation, execution and analysis utilities |
| [skills](skills/README.md) | Reusable agent instructions and supporting resources |
| [benchmark](benchmark/README.md) | Published computational references, source data and comparisons |
| [tests](tests/README.md) | Environment validation and scientific tests |

Use stable task IDs `TASK-001`–`TASK-005` and benchmark IDs `BM-001`–`BM-005`. Task folders append a descriptive slug; configuration filenames and run/result directories use the stable task ID. Use matching task/run IDs across configuration, execution records, results and evaluation. The tree defines the layout; run-specific files are created during actual executions. [ENVIRONMENT_SPEC.md](ENVIRONMENT_SPEC.md) defines the scientific contract, [STATUS.md](STATUS.md) records current coverage, and [MODELS_AND_TOOLS.md](MODELS_AND_TOOLS.md) describes method selection.

Follow the [contribution guide](../../CONTRIBUTING.md) for artifact naming and provenance.

Run the portable [documentation validator](scripts/validate_specification.py) from the repository root:

```bash
python environments/bispecific_antibody_design/scripts/validate_specification.py
```
