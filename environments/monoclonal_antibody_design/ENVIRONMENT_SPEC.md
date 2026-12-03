# Monoclonal Antibody Design Environment Specification

**Environment ID:** `monoclonal_antibody_design`

## Scope

Monoclonal IgG, Fab, Fv, scFv and VHH workflows for reference-guided refinement, epitope/framework-conditioned design, CDR reconstruction, sequence–structure co-design, developability and supplied-panel assessment. Each task defines its target, antibody format, permitted edits and acceptance criteria.

## Inputs and constraints

Use the target/parent sequences, structures, chain assignments, editable regions, protected residues and reference panel declared by the task. Record exact input snapshots or immutable references with checksums. Do not substitute a different target, construct, antigen state or reference without an explicit task change. Source papers and benchmark values remain separate from newly computed measurements.

## Directory contract

| Location | Contract |
|---|---|
| `tasks/<task-id>-<slug>/task.md` | Scientific objective, inputs, workflow constraints and acceptance criteria |
| `config/tasks/<task-id>/<run-id>.json` | Canonical task/run identity, status, execution mode and compact configuration |
| `runs/<task-id>/<run-id>/` | Input manifest, workflow, scientific inputs, code and logs |
| `runs/<task-id>/<run-id>/inputs/raw/` | Available original scientific inputs |
| `runs/<task-id>/<run-id>/inputs/processed/` | Available final prepared scientific inputs |
| `runs/<task-id>/<run-id>/logs/` | Existing execution logs in their retained structure |
| `results/<task_id>/<run_id>/` | Reports, actual outputs and artifact provenance |
| `scripts/` | Optional environment-wide scripts; none currently included |
| `benchmark/definitions/` | Task-specific reference methods and evaluation rules |
| `benchmark/reference_data/` | Reference datasets or documented numerical references |
| `benchmark/evaluation/` | Run-identified comparisons and provenance |
| `tests/` | Optional environment-wide tests; none currently included |

The [main README](README.md) explains navigation. The [task](tasks/README.md), [configuration](config/README.md), [run](runs/README.md), [result](results/README.md) and [benchmark](benchmark/README.md) READMEs explain each directory.

## Identity and configuration

Every run belongs to one stable `task_id` and has a task-scoped `run_id`. The compact configuration at `config/tasks/<task-id>/<run-id>.json` records task/run identity, model, subagent mode and token fields. Input manifests and result provenance identify that same task/run pair. Execution status is recorded with the results.

`main_subagent_name` and `subagent_name` identify observed specialist roles. A requested or configured agent is not proof it ran. Conversation records preserve native session IDs, observed hierarchy and usage scope. Whole-conversation token counters cannot be allocated to individual scientific workflows without instrumentation.

## Execution records

`input_manifest.json` records retained scientific inputs and their checksums. `workflow.md` explains the actual method. Scientific scripts, static code configuration and package directories remain in `code/`, preserving relative imports. Existing execution logs retain their previous structure under `logs/`.

`inputs/raw/` holds original scientific inputs; `inputs/processed/` holds final tool-ready inputs. Empty groups are omitted. Unnecessary, ambiguous or superseded inputs are removed rather than moved into a new log archive. The run root uses the compact owner-selected structure; the separate configuration record supplies identity, status and mode.

Scientific records and conversation-evidence records have distinct `record_kind` values. A conversation-evidence record is not another independent scientific execution. Failed and partial runs remain represented with their evidence gaps; unavailable timestamps, versions and measurements must not be invented.

## Outputs and provenance

`REPORT.md` links the actual result files. `provenance.json` lists their paths, checksums and matching task/run/configuration identity. Candidate and sequence identifiers connect tables, FASTA records, structures, metrics and shortlists. Include only outputs actually produced or explicitly identified supporting references. Record masks, model versions, seeds, selection rules, evaluated counts and excluded candidates where available.

Metadata aliases `@run/` and `@results/` resolve within the linked run and result directory. Older scientific records may use `@src/` with the execution directory declared by `paths.src`. Numeric reference values, measured outcomes and unavailable endpoints retain their distinct labels.

## Evaluation and acceptance

Apply the task-specific metric definition, molecular scope, predictor, reference structure, atom selection, alignment and sampling rule. Compare candidate and control under matched conditions. Report missing inputs, invalid structures, failed eligibility gates, uncollected jobs and non-comparable endpoints explicitly. Workflow closure does not imply a valid candidate, paper-equivalent benchmark reproduction or experimental efficacy.

Technical review considers metadata, paths and hashes. Scientific acceptance requires the evidence specified by the task. No common molecular execution controller is supplied by this package; individual code files can depend on their recorded software and model environment.

## Organization

Task definitions retain their full `TASK-XXX-descriptive-slug` folder names. Configurations, runs, results and benchmark folders use `TASK-XXX`. Run-ID filenames and folders remain identical across these sections.
