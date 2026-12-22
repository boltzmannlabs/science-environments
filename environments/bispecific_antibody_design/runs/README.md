# Runs

Record each execution under its task and run IDs:

```text
runs/
├── README.md
└── <task-name>/
    └── <RUN-ID>/
        ├── run.json
        ├── resolved_config.json
        ├── input_manifest.json
        ├── workflow.md
        ├── code/
        ├── inputs/
        │   └── execution_records/
        └── logs/
```

`run.json` links the task, configuration, execution status and results. `resolved_config.json` preserves effective settings; `input_manifest.json` records molecular input identities, mappings and checksums. `workflow.md` explains the method actually executed.

Keep run-specific code in `code/`, source inputs and tool receipts in `inputs/`, and activity/failure logs in `logs/`. Retain partial and failed runs with their evidence.

Use matching identities in [configuration](../config/README.md), [results](../results/README.md) and [benchmark evaluation](../benchmark/evaluation/README.md).
