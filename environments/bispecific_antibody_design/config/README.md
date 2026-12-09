# Configuration

Task/run profiles use the following layout:

```text
config/
├── README.md
└── tasks/
    └── <task_id>/
        └── <run_id>.json
```

Profiles identify the task, run, execution mode, methods and input references. Include model/agent metadata when observed; leave unknown values explicitly unavailable.

Preserve exact scientific settings and hashes in `runs/<task_id>/<run_id>/resolved_config.json`. Use the same identities in [runs](../runs/README.md) and [results](../results/README.md).
