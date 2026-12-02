# Small-molecule hit identification

This environment documents tasks that prioritise candidates from a fixed small-molecule library using a supplied target and reference controls. It preserves two historical computational runs and their evaluator reviews.

| Task | Configuration | Run | Report | Benchmark |
| --- | --- | --- | --- | --- |
| [TASK-001 — D2R peripheral candidate prioritisation](tasks/TASK-001-d2r-peripheral-candidate-prioritisation/task.md) | [Profile](config/tasks/TASK-001.json) | [RUN-RSI](runs/TASK-001/RUN-RSI/run.json) | [Result](results/TASK-001/RUN-RSI/REPORT.md) | [BM-001](benchmark/definitions/BM-001/README.md) |
| [TASK-002 — SARS-CoV-2 Mpro hit prioritisation](tasks/TASK-002-sars-cov2-mpro-hit-prioritisation/task.md) | [Profile](config/tasks/TASK-002.json) | [RUN-20261113-92fadb](runs/TASK-002/RUN-20261113-92fadb/run.json) | [Result](results/TASK-002/RUN-20261113-92fadb/REPORT.md) | [BM-002](benchmark/definitions/BM-002/README.md) |

## Use the task materials

Start with the task definition and its configuration profile. Open the pinned source bundle from the configuration and resolve its input paths from the original environment root. Supply the execution agent with the selected task and its declared inputs. The benchmark definitions and historical results are evaluator materials.

The reconstructed task profiles document the published input and output contract. The run records separately link the receipt-verified submitted files, client-side settings, and selected agent-side events. Historical start and finish times, exact execution code revisions, resolved backend settings, and worker logs are marked unavailable.

## Validate the records

From the repository root, install PyYAML and run the validator with Python 3.12.

```sh
python -m pip install PyYAML==6.0.3
python environments/small-molecule-hit-identification/scripts/validate_run_records.py --fetch-pins
```

The validator checks the task, profile, run, result, and benchmark references. It rehashes pinned source blobs, submitted files, and original result artifacts, checks JSON and YAML, and reconciles the Mpro coverage table with the trace while preserving the agent assessment as submitted. If you have the original Mpro score CSV and SDF ZIP, pass `--mpro-exports DIRECTORY` to verify their recorded checksums, recognise the platform failure markers, and derive coverage directly from both exports.

This environment has no reusable `src/` package or `tests/` directory; the validator above is its technical check.

## Environment documentation

- [Environment specification](ENVIRONMENT_SPEC.md)
- [Status and evidence limits](STATUS.md)
- [Models and tools](MODELS_AND_TOOLS.md)
- [Migration map](MIGRATION.md)
- [Repository structure](../../README.md) and [contribution guide](../../CONTRIBUTING.md)
- [Tracking issue #123](https://github.com/boltzmannlabs/science-environments/issues/123)
