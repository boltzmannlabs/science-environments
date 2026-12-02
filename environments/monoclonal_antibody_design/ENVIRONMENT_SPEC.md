# Monoclonal Antibody Design Environment Specification

**Environment ID:** `monoclonal_antibody_design`

## Scope

Monoclonal IgG, Fab, Fv, scFv and VHH workflows for reference-guided refinement, epitope/framework-conditioned design, CDR reconstruction, sequence–structure co-design, developability and supplied-panel assessment. Each task defines its target, antibody format, permitted edits and acceptance criteria.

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
| `scripts/` | Placeholder for future shared command-line utilities |
| `benchmark/definitions/` | Task-specific reference methods and evaluation rules |
| `benchmark/reference_data/` | Reference datasets or documented numerical references |
| `benchmark/evaluation/` | Run-identified comparisons and provenance |
| `tests/` | Placeholder for future environment validation and tests |

The [main README](README.md) explains navigation. The [task](tasks/README.md), [configuration](config/README.md), [run](runs/README.md), [result](results/README.md), [source](src/README.md) and [benchmark](benchmark/README.md) READMEs explain each directory.

## Identity and configuration

Every run belongs to one stable `task_id` and has a task-scoped `run_id`. Configuration and result metadata must identify that same pair. `config_id`, version and SHA-256 identify the recorded settings. Exact captured settings remain in `resolved_config.json`; a metadata-enriched active profile has a separate `config_metadata_hash`.

`main_subagent_name` and `subagent_name` identify observed specialist roles. A requested or configured agent is not proof it ran. Conversation records preserve native session IDs, observed hierarchy and usage scope. Whole-conversation token counters cannot be allocated to individual scientific workflows without instrumentation.

## Execution records

`run.json` records configuration/input links, code and model identity where known, status, limitations and result location. `workflow.md` explains the actual method. Run-specific code lives with its inputs. `agent_scientist_log.md` and `execution_summary.md` document activity and decisions. Additional tool receipts, settings and manifests live under `inputs/execution_records/`.

Scientific records and conversation-evidence records have distinct `record_kind` values. A conversation-evidence record is not another independent scientific execution. Failed and partial runs remain represented with their evidence gaps; unavailable timestamps, versions and measurements must not be invented.

## Outputs and provenance

`REPORT.md` links the actual result files. `provenance.json` lists their paths, checksums and matching task/run/configuration identity. Candidate and sequence identifiers connect tables, FASTA records, structures, metrics and shortlists. Include only outputs actually produced or explicitly identified supporting references. Record masks, model versions, seeds, selection rules, evaluated counts and excluded candidates where available.

Metadata aliases `@run/` and `@results/` resolve within the linked run and result directory. Older scientific records may use `@src/` with the execution directory declared by `paths.src`. Numeric reference values, measured outcomes and unavailable endpoints retain their distinct labels.

## Evaluation and acceptance

Apply the task-specific metric definition, molecular scope, predictor, reference structure, atom selection, alignment and sampling rule. Compare candidate and control under matched conditions. Report missing inputs, invalid structures, failed eligibility gates, uncollected jobs and non-comparable endpoints explicitly. Workflow closure does not imply a valid candidate, paper-equivalent benchmark reproduction or experimental efficacy.

Technical validation checks metadata, paths and hashes. Scientific acceptance requires the evidence specified by the task. No common molecular execution controller is supplied by this package; individual code files can depend on their recorded software and model environment.
