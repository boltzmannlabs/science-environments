# Configuration

Store each run profile at:

```text
config/
├── README.md
└── tasks/
    └── <task_id>/
        └── <run_id>.json
```

Profiles contain task/run IDs, one model name, subagent names and flags, recorded input/output token counts, and available reasoning or budget settings. Omit unknown or empty values.

Use matching IDs in `runs/<task_id>/<run_id>/` and `results/<task_id>/<run_id>/`. Original settings and their hashes are recorded with the [run](../runs/README.md).
