# Environment import record

Imported on 2026-12-03 from the source environment (`<original-host>`) by copying the
server artifacts. The source data on the source environment was not moved, renamed, or
deleted. No GitHub repository was changed.

## Source runs

- Task 001:
  `<original execution environment>/task_001_antibody_ph_dependent_conformational_landscape/run_20261112_phland`
- Task 001 additional run record:
  `<original execution environment>/task_001_antibody_ph_dependent_conformational_landscape/runs`
- Task 002:
  `<original execution environment>/task_002_cd3_antibody_ph_dependent_conformational_clusters/run_20261125T095500Z`

## Local organization

| Content | Task 001 | Task 002 |
|---|---|---|
| Scientific results and reports | `results/TASK-001/run_20261112_phland/` | `results/TASK-002/run_20261125T095500Z/` |
| Inputs, prepared systems, logs, checkpoints, and attempt artifacts | `runs/TASK-001/` | `runs/TASK-002/run_20261125T095500Z/` |
| Analysis and execution code | `src/TASK-001/run_20261112_phland/` | `src/TASK-002/run_20261125T095500Z/` |
| Protocol and run manifests | `config/tasks/TASK-001/run_20261112_phland/` | `config/tasks/TASK-002/run_20261125T095500Z/` |

Task 001 retains the complete accepted 4 ns restrained equilibration dataset,
final CSV/JSON/Markdown outputs, preparation files, analysis code, patched
tooling, logs, the additional server run record, and validation evidence.

Task 002 retains the complete `06_results` tree, including saved frame arrays,
cluster assignments, bias histories, orientation outputs, stability results,
and all 147 representative PDB files. Its inputs, systems, failed CpHMD and
long-metadynamics attempts, logs, scripts, and manifests are also retained.

## Deliberate storage omission

Only 109 duplicated Task 001 software-diagnostic binary files were not copied:
files ending in `.xtc`, `.trr`, or `.edr` below the server's
`run_20261112_phland/software_validation/` directory. Their combined source
size is 29,063,621,016 bytes. The authoritative copies remain on the source environment at
the source path above. This omission does not include the accepted Task 001
equilibration trajectories and energies under `results/`.

## Verification

- Dry-run synchronization audit: zero pending files for Task 001 accepted
  equilibration, analysis, tooling, and filtered validation evidence.
- Dry-run synchronization audit: zero pending files for Task 002 run artifacts;
  all files from `06_results` are present locally.
- SHA-256 comparison passed for both runs' top-level reports, metrics,
  protocols, and manifests, plus the Task 001 final CSV files.
- The five local task definitions retained their pre-import SHA-256 values and
  were not edited.

The imported reports must be read for scientific status. Task 001 records
completed preparation but a closed production gate; Task 002 reports
`COMPLETED_WITH_LIMITATIONS` and documents the unexecuted constant-pH endpoint
and reduced sampling budget.
