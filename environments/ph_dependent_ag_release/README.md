# pH-dependent antigen binding and release

This package organizes the shared computational environment and its existing antibody case-study tasks. Read [ENVIRONMENT_SPEC.md](ENVIRONMENT_SPEC.md), then the selected [task](tasks/README.md). The workflow completes relevant modeling and static assessments before simulations assess the selected systems. The task controls the molecular context, pH conditions and required calculations.

## Package structure

```text
ph_dependent_ag_release/
├── ENVIRONMENT_SPEC.md
├── MODELS_AND_TOOLS.md
├── README.md
├── STATUS.md
├── benchmark/
│   ├── definitions/<task-id>/reference.md
│   ├── reference_data/
│   └── evaluation/<task-id>/comparisons/<run-id>/
├── config/
│   └── tasks/<task-id>.json
├── results/<task-id>/<run-id>/
│   ├── REPORT.md
│   ├── provenance.json
│   ├── evaluation.json
│   └── artifacts/
├── runs/<task-id>/<run-id>/
│   ├── run.json
│   ├── resolved_config.json
│   ├── input_manifest.json
│   ├── code/
│   └── inputs/{raw,processed}/
├── scripts/
├── src/
│   └── README.md
├── tasks/
│   ├── TASK-001-antibody-ph-dependent-conformational-landscape/
│   ├── TASK-002-cd3-antibody-ph-dependent-conformational-clusters/
│   ├── TASK-003-histidine-free-antibody-ph-dependent-contact-frequency/
│   ├── TASK-004-antibody-ph-dependent-protonation-and-hydration-energy/
│   └── TASK-005-antibody-complex-ph-dependent-hydration-and-clustering/
└── tests/
```

Result packages contain `REPORT.md`, `provenance.json`, `evaluation.json`, and normalized generated outputs under `artifacts/`. Post-hoc literature comparisons live under `benchmark/evaluation/`, with published references documented under `benchmark/definitions/` and retrieved source material under `benchmark/reference_data/`. The reorganization to this layout is recorded in `runs/TASK-001/_migration_log.json` and `results/_migration_log.json`; no scientific values were changed.

The directory names and capitalization follow the standardized environment layout. Each task has a stable `TASK-###` directory containing `task.md`; task-level configurations live at `config/tasks/<task_id>.json`, and run-specific resolved configurations, code, and execution records belong under matching `runs/<task_id>/<run_id>/` and `results/<task_id>/<run_id>/` paths. Tasks `TASK-001` through `TASK-005` have retained execution/checkpoint packages under `runs/`, `results/`, and `benchmark/evaluation/`. The guide specifies no preset candidate, finalist or replica counts. Existing tasks retain their own mandatory conditions and sampling requirements.

## Working with the tasks

Run from the environment root and save generated artifacts under the selected task's `results/<task_id>/<run_id>/` directory. Choose suitable open-source or eligible academic/noncommercial implementations, verify their licenses and capabilities, and record actual versions and native outputs. This package does not prescribe a scientific execution backend.

Task 001 points to the existing external input-only bundle. Other tasks require their verified molecular inputs to be supplied or recovered from permitted authoritative records. Read each task's input-access rules before discovery. The package does not contain held-out evaluator source papers or expected numerical answers; retained run and result records for `TASK-001` through `TASK-005` are preserved under `runs/` and `results/`. Keep independent evaluator material outside the execution context until outputs are frozen.

`src/` contains execution and evidence contracts. `scripts/` contains a package validator. `tests/` contains acceptance and scientific-review instructions. These are a documentation scaffold, not a scientific controller or an installed model/simulation environment.

## Package check

```bash
python3 -B scripts/validate_environment.py
```

The check reads the package without creating configuration, results or caches. Passing it verifies package organization, not completed scientific calculations.
