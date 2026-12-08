# Configuration

```text
config/
├── README.md
└── tasks/<task-id>/<run-id>.json|<run-id>/
```

Each `config/tasks/<task-id>/<run-id>.json` holds the canonical configuration identity record (`config_id`, `task_id`, `run_id`, `protocol_configs`, `run_record`, `result_path`), and `config/tasks/<task-id>/<run-id>/` holds reusable protocol and metric-selection configs (`protocol.json`, `nonmd_physical_protocol*.json`, `static_analysis_protocol.json`, `metric_selections.json`). Execution-specific records (`run.json`, `run_manifest.json`, `input_manifest.json`) live under `runs/<task-id>/<run-id>/`.
