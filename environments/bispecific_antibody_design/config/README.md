# Configuration

Reusable task-level profiles use `config/tasks/<TASK-ID>.json`:

```text
config/
├── README.md
└── tasks/
    └── <TASK-ID>.json
```

For example, `config/tasks/TASK-001.json` identifies `task_id: TASK-001`, `config_id: CFG-TASK-001` and `config_version`, together with methods, reusable settings and input references. Profiles are not keyed by run ID. Executable profiles are not included at Specification maturity.

Each execution records its configuration identity/version/hash in `runs/<TASK-ID>/<RUN-ID>/run.json` and preserves effective settings in `runs/<TASK-ID>/<RUN-ID>/resolved_config.json`. Keep observed model/agent metadata with that run.

Use matching task IDs in [tasks](../tasks/README.md), [runs](../runs/README.md), [results](../results/README.md) and benchmark records.
