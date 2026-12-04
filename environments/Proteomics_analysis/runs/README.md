# Historical execution records

All 14 historical proteomics executions are indexed below. These records describe the historical executions using archived inputs, outputs and recorded execution evidence. Scientific analyses and benchmark evaluators were not rerun.

## Contents of each run directory

- `run.json`: task/model identity, task-request and final-response timestamps, elapsed time, input/script/result links, output checksums, and public archive evidence.
- `input_manifest.json`: checksum-verified references to the existing task datasets. Inputs are shared by reference rather than copied again.
- `script_manifest.json`: public script copies or recovered code cells, their hashes, public code references and recorded execution steps, ordering, and limitations.
- `execution_evidence.json`: archive references, timing-boundary message numbers and hashes, model-usage evidence, and timing caveats.
- `logs/execution_events.jsonl`: a reconstructed chronological index of message timestamps, roles, tool names and finish reasons. It is not an original terminal log and contains no message bodies or raw terminal stdout/stderr.

All managed `path` values and links in JSON records are relative to the environment root, not the directory containing the JSON file. Public archive references identify preserved files without publishing private execution locations or account identifiers.

## Executions

| Task | First execution | Second execution |
| --- | --- | --- |
| TASK-001-proteomics-synthetic-imputation | [RUN-20261111-001](TASK-001-proteomics-synthetic-imputation/RUN-20261111-001/run.json) | [RUN-20261118-001](TASK-001-proteomics-synthetic-imputation/RUN-20261118-001/run.json) |
| TASK-002-proteomics-synthetic-normalization | [RUN-20261111-002](TASK-002-proteomics-synthetic-normalization/RUN-20261111-002/run.json) | [RUN-20261118-002](TASK-002-proteomics-synthetic-normalization/RUN-20261118-002/run.json) |
| TASK-003-proteomics-synthetic-differential-expression | [RUN-20261112-003](TASK-003-proteomics-synthetic-differential-expression/RUN-20261112-003/run.json) | [RUN-20261118-003](TASK-003-proteomics-synthetic-differential-expression/RUN-20261118-003/run.json) |
| TASK-004-proteomics-synthetic-protein-quantification | [RUN-20261112-004](TASK-004-proteomics-synthetic-protein-quantification/RUN-20261112-004/run.json) | [RUN-20261118-004](TASK-004-proteomics-synthetic-protein-quantification/RUN-20261118-004/run.json) |
| TASK-005-proteomics-end-to-end-mixed-proteome | [RUN-20261112-005](TASK-005-proteomics-end-to-end-mixed-proteome/RUN-20261112-005/run.json) | [RUN-20261118-005](TASK-005-proteomics-end-to-end-mixed-proteome/RUN-20261118-005/run.json) |
| TASK-006-proteomics-end-to-end-real-world-qc | [RUN-20261112-006](TASK-006-proteomics-end-to-end-real-world-qc/RUN-20261112-006/run.json) | [RUN-20261118-006](TASK-006-proteomics-end-to-end-real-world-qc/RUN-20261118-006/run.json) |
| TASK-007-proteomics-end-to-end-spike-in-low-abundance | [RUN-20261112-007](TASK-007-proteomics-end-to-end-spike-in-low-abundance/RUN-20261112-007/run.json) | [RUN-20261118-007](TASK-007-proteomics-end-to-end-spike-in-low-abundance/RUN-20261118-007/run.json) |

## Meaning and limitations

`status: historical_import` identifies an archive record. `execution_status: completed` reflects the original completion message and surviving matching outputs; it does not mean a new run or scientific revalidation was performed. Original code revisions and exact environment and runtime settings snapshots remain unknown. Available analysis settings remain in the original result manifests/reports and archived scripts.

Times are UTC and cover the task-request message through the final response, including retries, waits and interruptions. They are agent elapsed times, not isolated script runtimes. TASK-002-proteomics-synthetic-normalization's second execution includes input preparation/waiting; TASK-003-proteomics-synthetic-differential-expression's includes an approval timeout; TASK-006-proteomics-end-to-end-real-world-qc's includes an interruption. Their records retain the inclusive duration and describe those intervals separately.

Model fields identify the recorded model family or identifier associated with each execution. Recorded aliases do not independently establish an exact provider checkpoint.

Input and numerical-output hashes identify the archived files. Public script copies have path/setup adjustments, and selected saved analysis reports use sanitized input-path text. Manifests/provenance distinguish original and published hashes for changed copies. Historical acquisition details and every runtime step are not fully captured. Recovered cells may require persistent interpreter state, intermediate files or the `sci_tools` runtime; see the [script guide](../scripts/README.md).

Saved outputs are stored under `results/<task-folder>/<run-id>/artifacts/` and historical evaluator reports under the corresponding `evaluation/` directory. Each result package has `REPORT.md` and `provenance.json`, which link its run and actual preserved files. The run records use the updated local paths; private execution identifiers and locations are omitted from the public records. File moves and preservation records are in the [migration map](migration_map.json).

## Structure and naming scope

All task, run, result and script directories use the same full descriptive task ID as their task-folder name. The `task_id` field in metadata matches that full name exactly. Analysis settings are recorded in the original manifests, reports and scripts. Original artifact basenames are preserved.

## Public archive references

Public execution evidence uses archive-relative references and recorded message numbers, not private account/profile/session identifiers. Event indexes do not contain message bodies or raw terminal output. Original records are retained privately outside the published repository; their locations are not exposed here.

Published scripts default to preserved task inputs and a separate `work/<task-folder>/<run-id>/artifacts/` output directory. Optional `PROTEOMICS_INPUT`, `PROTEOMICS_OUTPUT` and `PROTEOMICS_WORKDIR` overrides are described in the [script guide](../scripts/README.md). Public-copy edits and their changed hashes do not indicate that a scientific run or benchmark evaluation was repeated.
