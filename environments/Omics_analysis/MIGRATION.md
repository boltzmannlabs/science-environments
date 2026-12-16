# Omics Analysis migration notes

Initial migration: 2026-11-28. Index and record updates: 2026-12-03. Task folder slug and evaluator-location normalization: 2026-12-03. Local path sanitization: 2026-12-04. Review follow-up (validator, checksums, storage): 2026-12-09.

## Preservation and provenance

[migration_map.json](migration_map.json) records original repository paths, current paths and SHA256 hashes, plus recovered profile-source files and run identities. Current task definitions and historical outputs are organized separately. Profile source files were read and copied, not edited. To remove machine-specific path disclosure, absolute paths in repository copies of provenance, manifests, reports, scripts, and logs were replaced with portable profile/runtime references or configurable script paths; scientific data outputs and scores were not changed. Where path sanitization changed a copied file, `migration_map.json` retains its source checksum and records the current sanitized-file checksum separately.

### Checksum fields

The same pair of values is recorded under different names in two kinds of record, and the two are kept equal:

| Record | Checksum before the change | Checksum of the file as published |
| --- | --- | --- |
| `migration_map.json` (`files`, `recovered_files`) | `sha256` | `current_sha256`, present only when the copy was modified; otherwise `sha256` |
| Run records (`provenance.json`, `script_manifest.json`, `input_manifest.json`) | `original_sha256`, present only where a path replacement changed the file | `sha256` |

After the 2026-12-04 pass, 18 run-record entries still held the pre-sanitization value in `sha256`. On 2026-12-09 each was given the published value in `sha256` and the earlier one in `original_sha256`, and the limitation sentences that described those files as unchanged were corrected. The 59 files changed by that pass are itemised under `path_sanitization.changed_files` in the map: 50 with profile or runtime references and 9 scripts with portable paths. [validate_structure.py](scripts/validate_structure.py) checks that a file listed in both a run record and the map carries the same two values, and that an entry labelled `original_file_preserved` does not describe a modified copy.

Large inputs that are byte-identical across runs are stored once. `matrix.mtx` and `pbmc3k_filtered_gene_bc_matrices.tar.gz` under both Task 04 runs were identical to the Task 01 copies. The duplicates (68 MB) were removed on 2026-12-09. The Task 04 manifests refer to the Task 01 files with `availability: preserved_reference`, keep each run's own `source_path`, and name the removed copy in `duplicate_copy_removed`; the map's `recovered_files` entries marked `replaced_by_reference` record each removal.

This archive uses the established `Omics_analysis` environment name. Task folders use full lowercase kebab-case names listed in `tasks/README.md`; metadata retains stable IDs such as `TASK-004` and preserves prior identifiers in `legacy_task_id`. Former folder slugs and normalized paths are recorded in `migration_map.json`. The user confirmed GPT-6-sol for tasks 01–04 `run_1`, and discoveryrsi for task 04 `run_2` (`endtoend2`).

Task 1 is the identifier-convention pilot. Its previous task ID `01_pbmc3k_qc_filtering`, run ID `omics-01-run-1`, config ID `cfg-omics-01-run-1`, and result ID `result-omics-01-run-1` map to stable task ID `TASK-001`, run `RUN-20261101-001`, config `CFG-TASK-001`, and result `RESULT-RUN-20261101-001`; its benchmark ID is `BM-001`. Its full folder name is `TASK-001-pbmc3k-qc-filtering`. The run ID date uses the recorded task-prompt date. `migration_map.json` records the old-to-new identifier and path mapping.

## Historical filenames

Historical artifact names retain their recorded identity and provenance. They are not all guaranteed to meet the current generated-artifact filename convention. New executions should use the upstream naming convention from the outset. Any renaming of historical outputs should be based on recorded evidence and reviewed as a migration.

## Original code and reports

Recovered analysis scripts are historical evidence. Local input/output paths in the nine scripts that used them were made portable with relative defaults or `OMICS_INPUT_FILE` / `OMICS_OUTPUT_DIR` environment variables; each run's script manifest records the checksum before and after that change. This path-only adaptation does not establish that a script can be rerun without restoring its inputs and dependencies. Benchmark evaluator code is organized under `benchmark/evaluation/`; original PBMC scorer modules are archived under `benchmark/evaluation/pbmc3k_benchmark/legacy_originals/` because module contents had been assigned to incorrect filenames. Report-dependent PBMC scoring remains unavailable; the QC-only task 01 rubric is unaffected.

The original task 01 report was truncated in the repository. Its full recovered counterpart is `source_analysis_report.txt`; the shorter report is also retained. Tasks 02 and 03 also have differing source reports preserved separately. Existing evaluator outputs were not recomputed after adding recovered files, so historical metrics describe the old submitted artifact sets.

## Inputs and configurations

Input availability, source paths and checksums are recorded per run. Exact historical input use is not universally verified. Task 07 and Task 08 Run 2 input references are checksum-matched to preserved inputs; consult their run manifests. Historical dependency information is a reported record, not proof that every analysis used a single shared environment.

### Tasks 05 and 06 Run 2: missing inputs and scripts

Both second executions have archived outputs but incomplete execution evidence.

| Item | Status | Recorded in |
| --- | --- | --- |
| Input files given to the agent | The same files as Run 1, based on user confirmation | `input_manifest.json` of each Run 2 run |
| Directory used during Run 2 | Unknown | `execution_directory_status` in the input manifest; a `limitations` entry in `run.json` |
| Input paths in the Run 2 manifest | References to the preserved Run 1 snapshots (`availability: preserved_reference`), not verified Run 2 execution paths | `input_manifest.json`, with `snapshot_reference_run_id` |
| Run 2 analysis scripts | Not recovered: the script list is empty and marked `availability: "unavailable"` | `script_manifest.json`, `provenance.json`, `REPORT.md` |

Run 1 scripts are not substitutes for the missing Run 2 scripts and are not listed in any Run 2 record. The exact Run 2 workflows cannot be reproduced from the archived packages alone, and recovering the original Run 2 scripts and execution paths remains open (see [STATUS.md](STATUS.md)). The validator enforces this: a run may list only code stored under its own script folder, an empty script list must be marked unavailable, and an input path that points into another run must carry the reference marker, a note and a snapshot reference that resolves to a recorded run of the same task.

Run records retain configuration identifiers and checksums where available. These migration records do not establish the original resolved runtime settings. The migration base commit identifies the checkout used during reorganization; it is not the original analysis code revision. Migration date is not an execution date. The base commit, `4b4e55b3`, is on the pull request branch `saneeya/omic` and not on `main`, so run `git fetch origin saneeya/omic` before the validator to have the pre-migration checksums compared with git; without that commit the validator reports that the comparison was skipped.

No verified configuration snapshots are included in this environment; therefore no `config/` directory was added. `src/` and `docs/decisions/` are omitted because this environment has no reusable source package or decision records to place there. `tests/` holds the archive validator's contract tests and the PBMC scorer's contract tests, which were run during the migration on 2026-11-28 and are kept in the layout used since 2026-12-03.

## Large datasets and storage

The repository has no written storage policy and does not use Git LFS; the `antibody_design` environment already stores files of 19–49 MB directly. This change adds 374 files and about 460 MB, which is 68 MB less after the duplicate inputs above were removed. No file reaches GitHub's 100 MB limit; two exceed its 50 MB warning threshold. The 14 files above 10 MB total 367 MB:

| Size | File | Why it is kept |
| --- | --- | --- |
| 71.6 MB | `runs/TASK-007-melanoma-tumor-ecosystem/RUN-20261105-001/input/gse72056_melanoma_single_cell_revised_v2.txt.gz` | Agent input for task 07, also referenced by checksum from its Run 2 |
| 64.5 MB | `tasks/TASK-008-dlpfc-spatial-domain-identification/input/dlpfc_151673_agent_input.h5ad` | Agent-facing input for task 08; already on `main` under its former path |
| 42.5 MB | `runs/TASK-010-macrophage-lps-bulk-rnaseq/RUN-20261127-001/input/homo_sapiens.grch38.96.gtf.gz` | Reference annotation used by task 10 |
| 27.7 MB, 27.2 MB | `runs/TASK-005-single-cell-stimulation-response/RUN-20261105-001/input/gsm2560249_2.2.mtx.gz`, `gsm2560248_2.1.mtx.gz` | Source matrices for task 05 |
| 26.9 MB | `runs/TASK-001-pbmc3k-qc-filtering/RUN-20261101-001/input/matrix.mtx` | Agent input for tasks 01 and 04; now the single copy |
| 19.2 MB, 12.7 MB, 11.8 MB, 10.8 MB, 10.8 MB | `.h5ad` objects under `results/` and `runs/` | Historical inputs and outputs, each recorded by checksum |
| 15.7 MB | `runs/TASK-006-myeloid-progenitor-lineages/RUN-20261105-001/input/gse72857_umitab.txt.gz` | Source matrix for task 06 |
| 13.0 MB, 12.4 MB | `de_results.csv` (task 05, Run 2) and `cluster_markers.csv` (task 04, Run 1) under `results/` | Historical agent outputs |

The seven `.h5ad` files (136 MB) are each unique. Where an input was obtained as a download archive, the run keeps both the archive and its extracted matrix; that is the recorded shape of the input and was left as is.

Git LFS was considered and is not used by this change. Adopting it is a repository-level decision: an attribute policy, git-lfs on every contributor's machine, separate storage and bandwidth allowances, and a rewrite of the branch history to move blobs that are already committed, which would also change the migration base commit. That is outside this environment's scope, and every file is within GitHub's limits as committed. If maintainers adopt Git LFS, the natural first candidates are `*.h5ad` and the files above 20 MB.

The inventory can be regenerated from the repository root with `git ls-tree -r -l HEAD environments/Omics_analysis | sort -k4 -n | tail -20`.

## Scope

Changes are limited to this environment. Descriptive folder slugs were normalized to lowercase kebab-case and evaluator files were placed under `benchmark/evaluation/`; `migration_map.json` records these moves and current paths. Absolute local paths were removed from public-facing text and metadata; `profile://<profile>/<relative-path>` and `runtime://<component>/<relative-path>` retain source context without exposing a machine-specific root. Repository-wide README/CONTRIBUTING files remain as checked out; current GitHub conventions were consulted separately. No commit, push, analysis rerun, model call, or scientific environment installation was performed.

The review follow-up of 2026-12-09 restored the validator and tests, corrected per-run checksums and two provenance field names, itemised the sanitized files, removed duplicate inputs and reviewed storage. It reran no analysis and recomputed no score.
