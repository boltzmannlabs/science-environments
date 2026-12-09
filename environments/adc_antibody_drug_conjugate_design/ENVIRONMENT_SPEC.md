# Antibody-Drug and Nanobody-Drug Conjugate Design Environment Specification

**Environment ID:** `adc_antibody_drug_conjugate_design`

## Scope

Computational site-specific conjugation site selection (engineered cysteines / THIOMAB, sortase, microbial transglutaminase), Drug-to-Antibody Ratio (DAR) vs. hydrophobic surface burden and aggregation risk, cleavable vs. non-cleavable linker-payload physicochemical matching, ADC Fc-silencing vs. effector-competent scaffold pairing, and nanobody-drug conjugate (NDC) rapid-penetration design.

## Out of Scope

Small-molecule cytotoxic payload de novo synthesis (`synthetic_chemistry`), unconjugated monoclonal CDR discovery (`monoclonal_antibody_design`), and in vivo maximum-tolerated-dose (MTD) toxicology qualification (computational DAR/hydrophobicity scores are proxies only).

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
