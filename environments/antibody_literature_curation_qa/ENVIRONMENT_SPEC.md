# Antibody Literature Curation and Scientific QA Environment Specification

**Environment ID:** `antibody_literature_curation_qa`

## Scope

Multi-document scientific information extraction (sequences, targets, kinetics, assay conditions into structured schemas with exact provenance), patent SEQ ID NO resolution, SPR/BLI assay interpretation, experimental control design, go/no-go therapeutic discovery decisions, and evidence-tier overclaim auditing. Directly implements the P1 benchmark track identified in `research/antibody_design/research-notes.md`.

## Out of Scope

De novo molecular structure generation or physics-based docking/MD simulation (covered by the molecular design environments).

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
