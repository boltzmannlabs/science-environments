# Runs

```text
runs/<task-id>/<run-id>/
├── run.json                 canonical execution record linked to config & results
├── resolved_config.json     run-specific resolved configuration
├── input_manifest.json      input snapshot provenance and SHA-256 hashes
├── run_manifest.json        retained detailed run manifest (where recorded)
├── config/                  run-specific protocol and metric-selection files
├── inputs/
│   ├── raw/                 original scientific inputs
│   └── processed/           prepared inputs and systems
└── logs/                    sanitized execution and failure logs
```

Run-specific execution scripts (`code/`) and analysis files (`analysis/`) live under `runs/<task-id>/<run-id>/`. Migration operations are recorded in `runs/TASK-001/_migration_log.json` and `results/_migration_log.json`.

| Task | Runs |
| --- | --- |
| `TASK-001` | `run_001_final` (previous ID `run_20261112_phland`), `run_002_nonmd`, `run_003_server` (previous ID `run_20261123T2112Z`) |
| `TASK-002` | `run_001_final` (previous ID `run_20261125T095500Z`), `run_002_nonmd` |
