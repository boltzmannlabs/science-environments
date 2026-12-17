# Status

The scientific specification and existing task definitions have been packaged in the requested directory layout. The model-first, simulation-second specification is copied unchanged. Task copies preserve scientific objectives and protocol constraints; only their input/output location wording is adjusted for this package.

**Maturity: In Progress.** Tasks `TASK-001` and `TASK-002` have retained partial/non-MD execution packages under `config/tasks/`, `runs/`, `results/`, and `benchmark/evaluation/`; tasks `TASK-003`, `TASK-004`, and `TASK-005` are defined under `tasks/` and have not been run yet. No experimental validation is claimed.

The input-only bundle referenced by Task 001 remains outside the package. Other tasks still require verification of exact molecular identities, structures, physical parameters and analysis definitions before affected calculations. Record missing prerequisites rather than constructing unsupported inputs.

The scripts validate package organization. Execution adapters, a runtime controller and scientific regression tests have not been implemented here. Use the specification and selected task as the instructions for an executing agent.


## Layout alignment

Reorganized to the `science-environments` conventions (reference: `environments/monoclonal_antibody_design` and four-stage `evaluation.json` framework):
- `config/tasks/<task-id>.json` holds task-level configuration records.
- `runs/<task-id>/<run-id>/` holds `run.json`, `resolved_config.json`, run-specific protocol configs (`config/`), `input_manifest.json`, execution manifests, `inputs/{raw,processed}/`, and sanitized `logs/`.
- `results/<task-id>/<run-id>/` holds `REPORT.md`, `provenance.json`, `evaluation.json`, and normalized generated outputs under `artifacts/`.
- `benchmark/` separates `definitions/`, `reference_data/`, and `evaluation/`.
- Migration operations are logged in `runs/TASK-001/_migration_log.json` and `results/_migration_log.json`. No scientific values or task definitions (`TASK-001`–`TASK-005`) were altered.
