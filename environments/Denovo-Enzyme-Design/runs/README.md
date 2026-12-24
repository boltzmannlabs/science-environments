# Runs

Execution records are organized as `runs/<task-id>/<run-id>/`. Each run must identify its task explicitly and link to its result directory when a result exists.

Currently retained:

- [`TASK-001/RUN-HISTORICAL-001/`](TASK-001/RUN-HISTORICAL-001/) — historical RFdiffusion2 retroaldolase record. `RUN-HISTORICAL-001` is the migration-assigned canonical run ID; `GLP1_p03_variable_s02` remains its campaign label.

## Wave-1 Scaling Runs (`TASK-008`..`TASK-017`)

- 12 Wave-1 multi-config runs are indexed in [registry.json](registry.json) under `runs/TASK-XXX/<run-id>/` (legacy `TASK-001` preserved untouched).
