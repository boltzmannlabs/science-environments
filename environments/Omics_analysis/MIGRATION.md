# Omics Analysis migration notes

Initial migration: 2026-11-28. Index and record updates: 2026-12-03. Task folder slug and evaluator-location normalization: 2026-12-03. Local path sanitization: 2026-12-04.

## Preservation and provenance

[migration_map.json](migration_map.json) records original repository paths, current paths and SHA256 hashes, plus recovered profile-source files and run identities. Current task definitions and historical outputs are organized separately. Profile source files were read and copied, not edited. To remove machine-specific path disclosure, absolute paths in repository copies of provenance, manifests, reports, scripts, and logs were replaced with portable profile/runtime references or configurable script paths; scientific data outputs and scores were not changed. Where path sanitization changed a copied file, `migration_map.json` retains its source checksum and records the current sanitized-file checksum separately.

This archive uses the established `Omics_analysis` environment name. Task folders use full lowercase kebab-case names listed in `tasks/README.md`; metadata retains stable IDs such as `TASK-004` and preserves prior identifiers in `legacy_task_id`. Former folder slugs and normalized paths are recorded in `migration_map.json`. The user confirmed GPT-6-sol for tasks 01–04 `run_1`, and discoveryrsi for task 04 `run_2` (`endtoend2`).

Task 1 is the identifier-convention pilot. Its previous task ID `01_pbmc3k_qc_filtering`, run ID `omics-01-run-1`, config ID `cfg-omics-01-run-1`, and result ID `result-omics-01-run-1` map to stable task ID `TASK-001`, run `RUN-20261101-001`, config `CFG-TASK-001`, and result `RESULT-RUN-20261101-001`; its benchmark ID is `BM-001`. Its full folder name is `TASK-001-pbmc3k-qc-filtering`. The run ID date uses the recorded task-prompt date. `migration_map.json` records the old-to-new identifier and path mapping.

## Historical filenames

Historical artifact names retain their recorded identity and provenance. They are not all guaranteed to meet the current generated-artifact filename convention. New executions should use the upstream naming convention from the outset. Any renaming of historical outputs should be based on recorded evidence and reviewed as a migration.

## Original code and reports

Recovered analysis scripts are historical evidence. Local input/output paths in scripts that used them were made portable with relative defaults or `OMICS_INPUT_FILE` / `OMICS_OUTPUT_DIR` environment variables; this path-only adaptation does not establish that a script can be rerun without restoring its inputs and dependencies. Benchmark evaluator code is organized under `benchmark/evaluation/`; original PBMC scorer modules are archived under `benchmark/evaluation/pbmc3k_benchmark/legacy_originals/` because module contents had been assigned to incorrect filenames. Report-dependent PBMC scoring remains unavailable; the QC-only task 01 rubric is unaffected.

The original task 01 report was truncated in the repository. Its full recovered counterpart is `source_analysis_report.txt`; the shorter report is also retained. Tasks 02 and 03 also have differing source reports preserved separately. Existing evaluator outputs were not recomputed after adding recovered files, so historical metrics describe the old submitted artifact sets.

## Inputs and configurations

Input availability, source paths and checksums are recorded per run. Exact historical input use is not universally verified. For Task 05 and Task 06 Run 2, the user confirmed that the same input files were provided as for Run 1. The manifests link to the archived Run 1 snapshots as traceability references; the Run 2 execution directories are unknown. Their Run 2 analysis scripts remain unavailable, and Run 1 scripts are not treated as substitutes. Task 07 and Task 08 Run 2 input references are checksum-matched to preserved inputs; consult their run manifests. Historical dependency information is a reported record, not proof that every analysis used a single shared environment.

Run records retain configuration identifiers and checksums where available. These migration records do not establish the original resolved runtime settings. The migration base commit identifies the checkout used during reorganization; it is not the original analysis code revision. Migration date is not an execution date.

No verified configuration snapshots are included in this environment; therefore no `config/` directory was added. `tests/`, `src/`, and `docs/decisions/` are also omitted because this environment currently has no test suite, reusable source package, or decision records to place there. The directory layout follows the reference's rule to include only relevant directories.

## Scope

Changes are limited to this environment. Descriptive folder slugs were normalized to lowercase kebab-case and evaluator files were placed under `benchmark/evaluation/`; `migration_map.json` records these moves and current paths. Absolute local paths were removed from public-facing text and metadata; `profile://<profile>/<relative-path>` and `runtime://<component>/<relative-path>` retain source context without exposing a machine-specific root. Repository-wide README/CONTRIBUTING files remain as checked out; current GitHub conventions were consulted separately. No commit, push, analysis rerun, model call, or scientific environment installation was performed.
