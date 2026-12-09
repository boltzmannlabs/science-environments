# Nanobody Therapeutic Engineering Environment Specification

**Environment ID:** `nanobody_therapeutic_engineering`

## Scope

Developability, property and safety engineering of lead nanobody candidates: aggregation and solubility profiling, thermal and colloidal stability, CDR3 conformation and FR2 tetrad liabilities, humanness and immunogenicity screening, and half-life-extension construct assessment. Each task defines its candidate panel, declared property objectives, methods and acceptance criteria.

## Inputs and constraints

Use the target/parent sequences, structures, chain assignments, editable regions, protected residues and reference panel declared by the task. Record exact input snapshots or immutable references with checksums. Do not substitute a different target, construct, antigen state or reference without an explicit task change. Source papers and benchmark values remain separate from newly computed measurements.

## Directory contract

| Location | Contract |
|---|---|
| `tasks/<task_id>/task.md` | Scientific objective, inputs, workflow constraints and acceptance criteria |
| `config/tasks/<task_id>/<run_id>.json` | Task/run-linked settings and scoped agent metadata |
| `runs/<task_id>/<run_id>/` | Execution record, exact configuration snapshot, input manifest, code and logs |
| `results/<task_id>/<run_id>/` | Reports, actual outputs and artifact provenance |
| `src/` | Reusable implementation and run-code catalogue |
| `scripts/` | Shared command-line utilities |
| `benchmark/definitions/` | Task-specific reference methods and evaluation rules |
| `benchmark/reference_data/` | Reference datasets or documented numerical references |
| `benchmark/evaluation/` | Run-identified comparisons and provenance |
| `tests/` | Environment validation and tests |

The [main README](README.md) explains navigation. The [task](tasks/README.md), [configuration](config/README.md), [run](runs/README.md), [result](results/README.md), [source](src/README.md) and [benchmark](benchmark/README.md) READMEs explain each directory.

## Identity and configuration

Every run belongs to one stable `task_id` and has a task-scoped `run_id`. Configuration and result metadata must identify that same pair. Exact captured settings remain in `resolved_config.json`.

## Execution records

`run.json` records configuration/input links, code and model identity where known, status, limitations and result location. `workflow.md` explains the actual method. Run-specific code lives with its inputs. Failed and partial runs remain represented with their evidence gaps; unavailable timestamps, versions and measurements must not be invented.

## Outputs and provenance

`REPORT.md` links the actual result files. `provenance.json` lists their paths, checksums and matching task/run/configuration identity. Candidate and sequence identifiers connect tables, FASTA records, structures, metrics and shortlists. Numeric reference values, measured outcomes and unavailable endpoints retain their distinct labels.

## Evaluation and acceptance

Apply the task-specific metric definition, molecular scope, predictor, reference structure, atom selection, alignment and sampling rule. Compare candidate and control under matched conditions. Report missing inputs, invalid structures, failed eligibility gates, uncollected jobs and non-comparable endpoints explicitly. Workflow closure does not imply a valid candidate, paper-equivalent benchmark reproduction or experimental efficacy.

Technical validation checks metadata, paths and hashes. Scientific acceptance requires the evidence specified by the task.
