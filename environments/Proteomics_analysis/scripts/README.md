# Proteomics analysis scripts

Scripts are organized as `<task-folder>/RUN-YYYYMMDD-NNN/`. [Run metadata and script manifests](../runs/README.md) link each execution to its public code references, checksums, execution order and limitations.

## Public script copies

The archive contains 16 historical script copies and 14 recovered execution cells. Public copies have path/setup adjustments that replace private execution locations with repository-relative defaults and optional environment overrides. Original and published hashes are distinguished in the script manifests. Private originals are retained outside the published repository without exposing their locations.

Recovered `cell_NNN.py` files originated as recorded `execute_code` arguments; `NNN` is a recorded message number, not a task number. They were not standalone files during the historical execution. Public-copy path/setup changes mean these files should not be described as byte-identical originals.

## Paths and execution

Run scripts from the environment root. For example:

```bash
python3 -B scripts/TASK-001-proteomics-synthetic-imputation/RUN-20261111-001/process_proteomics.py
```

| Optional environment variable | Behavior |
| --- | --- |
| `PROTEOMICS_INPUT` | Selects an input file; defaults to the matching preserved dataset under `tasks/<task-folder>/`. |
| `PROTEOMICS_OUTPUT` | Selects a new artifact directory; defaults to `work/<task-folder>/<run-id>/artifacts/`, rather than the archived `results/` tree. |
| `PROTEOMICS_WORKDIR` | Selects a scratch/cache workspace; defaults to `work/<task-folder>/<run-id>/`. |

Changing a path does not install dependencies or reproduce the historical runtime. Keep new outputs separate from archived results when overriding the destination. No archived scientific analysis was rerun to make these public-copy changes.

## Recovered code dependencies

TASK-004-proteomics-synthetic-protein-quantification's first execution used a persistent interpreter; its cells share variables/functions and include a failed verification followed by a successful check. Failed and exploratory cells are labelled evidence, not additional successful results.

TASK-006-proteomics-end-to-end-real-world-qc's second execution requires preparation cell 188 before analysis cell 194 because the latter reads the parquet intermediate produced by preparation. Its intermediate is `PROTEOMICS_WORKDIR/cache/pg.parquet`; the preparation cell creates the cache directory. Some recovered cells require the `sci_tools` runtime. Saved analysis reports remain in their result packages.

Syntax and checksum checks describe the published files; they do not establish scientific validity or certify a portable analysis environment. See the [task catalogue](../tasks/README.md), [environment specification](../ENVIRONMENT_SPEC.md) and per-run script manifests before execution.
