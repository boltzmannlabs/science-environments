# CAR-T and CAR-NK Extracellular Binder Design Environment Specification

**Environment ID:** `car_t_binder_design`

## Scope

Computational engineering of scFv and VHH/nanobody CAR ectodomains: eliminating surface aggregation and spontaneous CAR clustering (tonic signaling), rational affinity detuning (k_on / k_off / K_D) to spare low-antigen healthy tissues, VH–VL linker optimization, epitope membrane-proximity and spacer/hinge synapse modeling, and dual/tandem VHH-CAR architecture.

## Out of Scope

Intracellular CAR costimulatory domain signaling (4-1BB/CD28/CD3z) without ectodomain changes, viral vector manufacturing, and clinical CRS/ICANS safety qualification (in silico binder metrics cannot establish T-cell persistence or clinical safety).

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
