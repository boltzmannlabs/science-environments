# Configuration

Task/run profiles use `config/tasks/<task-name>/<RUN-ID>.json`:

```text
config/
├── README.md
└── tasks/
    └── <task-name>/
        └── <RUN-ID>.json
```

For example, `config/tasks/TASK-001-tnf-il23-tandem-vhh-design/RUN-20261202-001.json` is the layout for a profile identifying `task_id: TASK-001`, `run_id: RUN-20261202-001`, `config_id` and `config_version`, together with methods, settings and input references. The filename matches the run ID in its metadata. Executable profiles are not included at Specification maturity.

Each execution links that profile from `runs/<task-name>/<RUN-ID>/run.json` and preserves the exact effective settings in `runs/<task-name>/<RUN-ID>/resolved_config.json`. Keep observed model/agent metadata with that run.

Use matching task/run identities in [tasks](../tasks/README.md), [runs](../runs/README.md), [results](../results/README.md) and benchmark records.
