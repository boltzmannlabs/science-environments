# Configuration

```text
config/
├── README.md
└── tasks/
    ├── TASK-001.json
    └── TASK-002.json
```

Task-level configurations live at `config/tasks/<TASK-ID>.json`. Run-specific resolved configurations (`resolved_config.json`) and protocol parameter files (`config/*.json`) live under the corresponding `runs/<TASK-ID>/<RUN-ID>/` directory.
