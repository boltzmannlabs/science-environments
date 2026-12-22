# Runs

```text
runs/<task-id>/<run-id>/
├── run.json                 canonical execution record linked to config & results
├── resolved_config.json     run-specific resolved configuration snapshot
├── input_manifest.json      input snapshot provenance and SHA-256 hashes
├── run_manifest.json        retained detailed run manifest (where recorded)
├── code/                    run-specific execution & analysis scripts
├── inputs/
│   ├── raw/                 original scientific inputs
│   └── processed/           prepared inputs and systems
└── logs/                    sanitized execution and failure logs
```

Run-specific execution code lives under `runs/<task-id>/<run-id>/code/` (`src/` is reserved for reusable, environment-level code). Migration operations are recorded in `runs/TASK-001/_migration_log.json` and `results/_migration_log.json`.

| Task | Runs |
| --- | --- |
| `TASK-001` | `run_001_final` (previous ID `run_20261112_phland`), `run_002_nonmd`, `run_003_server` (previous ID `run_20261123T2112Z`) |
| `TASK-002` | `run_001_final` (previous ID `run_20261125T095500Z`), `run_002_nonmd` |
| `TASK-003` | `run_001` |
| `TASK-004` | `run_001_server` |
| `TASK-005` | `run_001` |
