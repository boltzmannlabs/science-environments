# Tests: archive validation

`validate_archive.py` reproduces the structural, syntax, identifier, checksum, link and privacy checks reported in [STATUS.md](../STATUS.md). Any contributor can run it to confirm that the migrated archive is internally consistent.

**Scope: archival validation only.** The script never runs an analysis script and never re-scores a benchmark. A pass shows that the published records, files and checksums agree with each other. It does not show that any analysis is scientifically correct, that the archived scripts would run today, or that the saved benchmark scores would be reproduced. Saved scores remain historical results; see [benchmark/SCORING.md](../benchmark/SCORING.md).

## How to run

Requirements: Python 3.8 or later. The default checks use only the standard library.

From the repository root:

```bash
python3 environments/Proteomics_analysis/tests/validate_archive.py
```

Optional:

```bash
# Also write the full report, including every failure, as JSON
python3 environments/Proteomics_analysis/tests/validate_archive.py --json archive_validation_report.json

# Also confirm that each evaluator starts and prints its help text.
# This imports the evaluator helpers (needs numpy, pandas and scipy; see ENVIRONMENT_SPEC.md)
# but performs no scoring.
python3 environments/Proteomics_analysis/tests/validate_archive.py --evaluator-help
```

The script prints `PASS` or `FAIL` for each check, lists failures, and exits with status 0 when everything passes and 1 otherwise, so it can be used in CI.

## What is checked

| Check | What it verifies |
|---|---|
| `structure` | Every task has `task.md`, an input dataset, a benchmark definition and an evaluator. Every run has `run.json`, `input_manifest.json`, `script_manifest.json`, `execution_evidence.json`, `logs/execution_events.jsonl`, a `scripts/` folder, and a result package with `REPORT.md`, `provenance.json`, `artifacts/` and `evaluation/`. |
| `json_syntax` | Every `.json` file parses, and every line of every `.jsonl` file parses. |
| `python_syntax` | Every `.py` file parses with `ast.parse`. Files are parsed, not imported or executed. |
| `identifiers` | `task_id`, `run_id` and `task_folder` in `run.json`, the three manifests and `provenance.json` match the folder names; `result_path` points to the matching result package. |
| `checksums` | Every SHA-256 recorded in run records, input and script manifests, execution evidence and provenance matches the file on disk. This covers task inputs, scripts, saved outputs, analysis reports, benchmark reports, logs, cross-references between records (for example `run_record_sha256`) and `task_definition_sha256`. Provenance artifact paths are resolved relative to their result folder, as documented in `provenance.json`. |
| `sanitization_record` | Every published hash in `runs/sanitization.json` matches the current file. |
| `migration_map` | Every file in `runs/migration_map.json` exists at its new path, and its hash matches the migration record, the later sanitization record, or a registered post-record change (below). |
| `path_bindings` | Each of the 23 scripts edited for publication declares the `PROTEOMICS_INPUT`, `PROTEOMICS_OUTPUT` and `PROTEOMICS_WORKDIR` overrides and contains no absolute-path string literals. This is a static check of the source; nothing is run. |
| `links` | Every relative link in every Markdown file resolves to an existing file. |
| `privacy` | No published text file contains an account home path (`/home/<user>`, `/Users/<user>`, `/root/`, `C:\Users\`) or a private profile location. |
| `limitations` | The historical limitations are still stated explicitly (see below). |
| `evaluator_help` | Only with `--evaluator-help`: each evaluator exits successfully with `--help`. |

## Historical limitations that the check protects

These facts cannot be recovered and must stay documented. The `limitations` check fails if any of them is removed:

- Every run keeps `status: historical_import`.
- `run.json`, `input_manifest.json`, `script_manifest.json` and `provenance.json` each keep a non-empty `limitations` list.
- Where `configuration.resolved_snapshot_available` is `false`, an explanatory `note` is present.
- Every event log is labelled `reconstructed_message_event_index`, because it is a message index, not an original terminal log.
- `STATUS.md`, `runs/README.md` and `ENVIRONMENT_SPEC.md` keep their statements that original code revisions and runtime snapshots are unavailable, that event logs are reconstructed, and that structural checks do not establish scientific correctness.

## When you change a file

Checksums are recorded in several places, so editing a recorded file makes the checks fail until the records are updated:

- **Run or result files** (manifests, provenance, artifacts, reports): update every record that stores the file's hash. The failure message names each one.
- **Documentation or other files that changed after the migration and sanitization records** (for example `STATUS.md`): do not rewrite the historical records. Add an entry to [post_record_changes.json](post_record_changes.json) with the path, the new hash and the reason. Get the hash with:

  ```bash
  python3 environments/Proteomics_analysis/tests/validate_archive.py --hash STATUS.md
  ```

Then rerun the validation and commit the updated records together with the change.
