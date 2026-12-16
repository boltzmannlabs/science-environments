# Omics Analysis Environment Specification

## Scope and scientific contract

This environment evaluates computational omics analysis across single-cell RNA-seq, spatial transcriptomics and bulk RNA-seq. Ten independent task definitions specify objectives, inputs, outputs, constraints and acceptance criteria; see the [catalogue](tasks/README.md). Historical artifacts are computational evidence, not experimental validation or proof of generalization.

Ten tasks and 15 historical execution records are indexed in this environment.

## Identity and path contract

- Task 1 has stable ID `TASK-001` and folder `TASK-001-pbmc3k-qc-filtering`; its previous ID and paths remain recorded in [migration_map.json](migration_map.json). Other task IDs retain their existing identifiers during this migration.
- Run IDs use `RUN-YYYYMMDD-NNN`; the same task folder and run ID appear under `runs/` and `results/`.
- `run.json` records task/run identity, configuration identifiers and checksums where available, input and script manifests, and the result package.
- No verified configuration snapshots are included in this environment. Existing configuration IDs and hashes are retained as recorded metadata; they do not recreate the settings, and `config_path` is null where the source file is unavailable.
- Input and script manifests identify preserved files and SHA256 values where available. If a run's inputs or scripts are unavailable, the manifest records that explicitly rather than inferring them from another run, and no run lists another run's scripts.
- Result provenance lists original and stored filenames, hashes, source paths, and the matching run record. Artifact paths are relative to the result package.
- In run records, `sha256` is the checksum of the file as published; `original_sha256` appears only where local path text was replaced and holds the earlier checksum. `migration_map.json` stores the same pair as `current_sha256` and `sha256`; see the [migration notes](MIGRATION.md#checksum-fields).
- Recorded configuration identifiers and checksums do not establish the original resolved runtime settings.

## Inputs, outputs and execution

Preserved inputs are stored under run-specific input folders; task 08's agent-facing input remains in its task folder. Large inputs that are byte-identical across runs are stored once and referenced by checksum. For Task 05 and Task 06 Run 2, the same input files as Run 1 were provided to the agent, based on user confirmation. Their manifests link to the preserved Run 1 snapshots for traceability; this does not identify the directory used during Run 2, which is unknown. Run 2 analysis scripts remain unavailable. External source metadata is descriptive and is not treated as an immutable input snapshot.

Results contain reports, tables, plots and recovered manifests/data objects. Where saved historical scores are present, they are under that result's `evaluation/` directory. Benchmark methods, reference files, and evaluator code are separated under `benchmark/definitions/`, `benchmark/reference_data/`, and `benchmark/evaluation/` respectively.

Most analysis scripts retain their historical bytes; nine that contained machine-specific paths use portable path defaults instead, and their manifests record both checksums. Reproduction requires a separate working directory with the appropriate software, mapped inputs and adapted paths. No automatic execution or environment provisioning is performed by structural validation. Dependency versions recorded by agents or scorers are reported claims unless independently verified; scorer and analysis environments are separate.

## Acceptance and failure handling

Structural acceptance requires valid identities, existing referenced files and matching checksums. It is checked with [validate_structure.py](scripts/validate_structure.py); see [Validate this archive](README.md#validate-this-archive). The validator enforces:

- task, run and result folders that agree with `task_id` and `run_id`, and run IDs of the form `RUN-YYYYMMDD-NNN`;
- manifests and provenance that name the same task, run and configuration as the run record;
- a `sha256` that matches the file for every referenced input, script and artifact, equal to the map's values where the map also lists the file;
- code listed only under the listing run's own script folder, an explicit `unavailable` marker for an empty script list, and reference markers for inputs kept under another run;
- no unlisted files in a run's input folder, script folder or result package;
- an explanation (a non-empty `limitations` list) wherever execution or configuration fields are null;
- parseable JSON and Python, resolving local Markdown links, and no user-home paths in any text file.

Validation failures must be reported, not bypassed by relabeling outputs. A pass is archive integrity only. Scientific acceptance remains task-specific and requires methodological review and evaluation using appropriate references. Unknown execution details remain unspecified unless supported by recorded evidence.

Historical imports use `status: historical_import` and `execution_status: unknown`: saved outputs do not prove a fully successful execution. Future executions should use queued/running/completed/failed/cancelled/partial and record actual dates, resolved settings and logs.

## Current limitations

See [STATUS.md](STATUS.md). This work did not execute analyses, reinstall scientific environments or recompute historical benchmark scores.
