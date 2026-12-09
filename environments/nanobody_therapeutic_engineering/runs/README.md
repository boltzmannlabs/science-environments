# Runs

Execution records use the following structure:

```text
runs/
├── README.md
└── <task_id>/
    └── <run_id>/
        ├── run.json
        ├── resolved_config.json
        ├── input_manifest.json
        ├── workflow.md
        ├── code/
        ├── inputs/
        │   └── execution_records/
        └── logs/
```

`run.json` identifies the task, configuration, execution status and result location. `resolved_config.json` preserves the original settings. The input manifest records source files and checksums; `workflow.md` describes the executed method.

Keep run-specific implementation in `code/`, preparation and supporting records in `inputs/`, and activity logs in `logs/`. Native conversation and delegation records, where present, belong under `inputs/execution_records/`.

The same task/run IDs connect the [configuration](../config/README.md) and [results](../results/README.md).
