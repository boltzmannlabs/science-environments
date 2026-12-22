# Results

```text
results/<task-id>/<run-id>/
├── REPORT.md
├── provenance.json
├── evaluation.json
├── metrics.json             (where produced)
└── artifacts/               normalized generated scientific outputs
```

Each result package links to its configuration and run record via `provenance.json`, includes a four-stage `evaluation.json` (`classification` `0`/`1`, `regression` `0–10`, no sub-scores), and stores generated outputs under `artifacts/` using `<artifact_id>_<tool_name>_<timestamp_utc>_<run_reference>_<model_identifier>_<parameters>.<extension>` with `original_filename` preserved in `provenance.json`.

Task-level post-hoc comparisons against published references live under `benchmark/evaluation/<task-id>/comparisons/`.

Each `provenance.json` records `run_reference` per artifact and `run_reference_map` mapping every `<run_reference>` filename token to its canonical `run_id`.
