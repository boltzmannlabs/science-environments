# Small-molecule hit identification

This environment documents tasks that prioritise candidates from a fixed small-molecule library using a supplied target and reference controls. It preserves two historical computational runs and their evaluator reviews.

| Task | Configuration | Run | Report | Benchmark |
| --- | --- | --- | --- | --- |
| [TASK-001 — D2R peripheral candidate prioritisation](tasks/TASK-001-d2r-peripheral-candidate-prioritisation/task.md) | [Profile](config/tasks/TASK-001.json) | [RUN-RSI](runs/TASK-001/RUN-RSI/run.json) | [Result](results/TASK-001/RUN-RSI/REPORT.md) | [BM-001](benchmark/definitions/BM-001/README.md) |
| [TASK-002 — SARS-CoV-2 Mpro hit prioritisation](tasks/TASK-002-sars-cov2-mpro-hit-prioritisation/task.md) | [Profile](config/tasks/TASK-002.json) | [RUN-20261113-92fadb](runs/TASK-002/RUN-20261113-92fadb/run.json) | [Result](results/TASK-002/RUN-20261113-92fadb/REPORT.md) | [BM-002](benchmark/definitions/BM-002/README.md) |

## Use the task materials

Start with the task definition and its configuration profile. Open the pinned source bundle from the configuration and resolve its input paths from the original environment root. Supply the execution agent with the selected task and its declared inputs. The benchmark definitions and historical results are evaluator materials.

The run records link to receipt-verified input snapshots, settings captured at submission, and selected agent-side trace events. The traces identify the original workspace outputs by filename and checksum. Backend runtime settings and worker logs remain unverified.

## Environment documentation

- [Environment specification](ENVIRONMENT_SPEC.md)
- [Status and evidence limits](STATUS.md)
- [Models and tools](MODELS_AND_TOOLS.md)
- [Migration map](MIGRATION.md)
- [Repository structure](../../README.md) and [contribution guide](../../CONTRIBUTING.md)
- [Tracking issue #123](https://github.com/boltzmannlabs/science-environments/issues/123)
