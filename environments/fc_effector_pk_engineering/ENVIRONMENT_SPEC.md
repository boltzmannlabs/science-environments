# Fc Effector, Isotype and PK Engineering Environment Specification

**Environment ID:** `fc_effector_pk_engineering`

## Scope

Constant-region (CH2–CH3 / lower hinge) Fc engineering decoupled from variable-domain antigen binding: multi-receptor FcγR selectivity, ADCC/ADCP enhancement, CDC/C1q tuning, Fc effector silencing, pH 6.0 vs. 7.4 FcRn recycling/PK extension, allotype robustness, CH2 thermostability repair, and non-IgG isotype selection.

## Out of Scope

Variable-domain CDR affinity maturation (`monoclonal_antibody_design`), bispecific CH3 heterodimer chain pairing alone (`bispecific_antibody_design/task_005`), and payload conjugation (`adc_antibody_drug_conjugate_design`).

## Inputs and Constraints

Use only the target sequences, structures, assay panels, numbering schemes, editable masks and reference records declared by each task. Record exact input snapshots or immutable external references with SHA-256 checksums. Source papers and benchmark values remain strictly separate from newly computed measurements. Do not conflate computational proxy scores with experimental assay outcomes or clinical qualification.

## Directory Contract

| Location | Contract |
|---|---|
| `tasks/<task_id>/task.md` | Scientific objective, inputs, workflow constraints, metrics and acceptance criteria |
| `config/tasks/<task_id>/<run_id>.json` | Task/run-linked settings and scoped agent metadata |
| `runs/<task_id>/<run_id>/` | Execution record, resolved config snapshot, input manifest, code and logs |
| `results/<task_id>/<run_id>/` | Reports, candidate tables, metrics, structures and SHA-256 provenance |
| `src/` | Reusable implementation modules |
| `scripts/` | Shared command-line automation utilities |
| `benchmark/definitions/<task_id>/reference.md` | Task-specific published reference methods, datasets and evaluation rules |
| `benchmark/reference_data/<task_id>/` | Immutable reference datasets or source manifests |
| `benchmark/evaluation/<task_id>/cross_run/` | Run-identified comparisons and provenance (populated after execution) |
| `tests/validate_environment.py` | Automated structural and traceability checks |

## Identity, Provenance and Evaluation

Every run belongs to one stable `task_id` and has a unique `run_id`. `run.json`, `resolved_config.json`, `input/manifest.json` and `results/<task_id>/<run_id>/provenance.json` must carry matching identifiers and SHA-256 checksums. Freeze candidate rankings or designs before exposing held-out experimental labels. Report signed correlations, calibration, failed-row counts and explicit limitations.
