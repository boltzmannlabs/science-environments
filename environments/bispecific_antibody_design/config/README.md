# Configuration

Reusable task-level profiles use `config/tasks/<task-name>.json`:

```text
config/
├── README.md
└── tasks/
    └── <task-name>.json
```

For example, `config/tasks/tnf-il23-tandem-vhh-design.json` identifies `task_id: TASK-001`, `config_id: CFG-TASK-001` and `config_version`, together with methods, reusable settings and input references. Profiles are not keyed by run ID. Executable profiles are not included at Specification maturity.

Each execution records its configuration identity/version/hash in `runs/<task-name>/<RUN-ID>/run.json` and preserves effective settings in `runs/<task-name>/<RUN-ID>/resolved_config.json`. Keep observed model/agent metadata with that run.

Use matching task IDs in [tasks](../tasks/README.md), [runs](../runs/README.md), [results](../results/README.md) and benchmark records.
