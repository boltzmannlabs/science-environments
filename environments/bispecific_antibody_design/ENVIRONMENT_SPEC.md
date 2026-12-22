# Bispecific Antibody Design Environment Specification

**Environment ID:** `bispecific_antibody_design`\
**Maturity:** Specification

## Scope

Computational design and assessment of tandem VHH, tandem scFv and IgG-like bispecific architectures. The task collection addresses domain order/linkers, recognition-arm optimization, CH1–Cκ pairing and Fc heterodimer assembly. Each task defines its molecular state, permitted changes and required evidence.

Assess recognition interfaces and assembly interfaces at their stated scope. Binary binding calculations, complete-construct geometry, chain-pairing preference and experimental function answer different questions. Retain those distinctions in every result and comparison.

## Inputs and constraints

Use verified target/parent sequences, complete construct sequences, structures, chain/head assignments, linkers, edit masks, protected positions and reference-panel identities. Record biological assemblies, target oligomers, glycans, termini, disulfides and missing-residue treatment where relevant. Keep maps between sequence positions, antibody numbering, coordinate indices and analysis selections.

Preserve input snapshots or immutable source references with SHA-256 checksums. Variant labels and PDB identifiers are provenance anchors; they do not replace complete molecular inputs. Essential unresolved identities receive an explicit input-readiness status before execution.

## Directory contract

| Location | Contract |
|---|---|
| `tasks/<task-name>/task.md` | Objective, target, input requirements, workflow, metrics and acceptance criteria |
| `config/tasks/<task-name>/<RUN-ID>.json` | Task/run profile with task, run and configuration identities |
| `runs/<task-name>/<RUN-ID>/` | Canonical run record, resolved settings, input manifest, code and logs |
| `results/<task-name>/<RUN-ID>/` | Actual scientific outputs, `REPORT.md` and `provenance.json` |
| `src/` | Reusable scientific implementation |
| `scripts/` | Shared command-line preparation, analysis and reporting utilities |
| `skills/` | Reusable execution and review instructions |
| `benchmark/definitions/<task-name>/reference.md` | Published measurements, molecular scope and comparison requirements |
| `benchmark/reference_data/` | Source-derived reference records with provenance |
| `benchmark/evaluation/<task-name>/<RUN-ID>/` | Evaluations linked to actual runs and source artifacts |
| `tests/` | Documentation, technical-contract and scientific-validation checks as implemented |

The [environment README](README.md) and folder guides provide navigation. Guide-only directories describe contribution contracts; they do not represent implemented executors or completed runs.

## Identity and configuration

The full task folder name combines its stable ID and descriptive slug, for example `TASK-001-tnf-il23-tandem-vhh-design`. This exact name replaces `<task-name>` across task directories, configuration task folders, runs, results and benchmark folders. Metadata retains stable task IDs `TASK-001`–`TASK-005` and the corresponding run IDs. Benchmark references identify the associated task. The [task catalogue](tasks/README.md) records the initial-to-stable ID migration.

Profiles belong in `config/tasks/<task-name>/<RUN-ID>.json`, with `config_id`, `task_id`, `run_id` and configuration version. The filename and metadata identify the same run. Every execution belongs to one stable `task_id` and one task-scoped `run_id`. Configuration, run, result and evaluation records carry the same identities. Record the configuration version/hash, actual software revisions, model/checkpoint identities, seeds, finite budget and declared selection rule. Preserve exact effective settings in `runs/<task-name>/<RUN-ID>/resolved_config.json`.

When agent execution metadata is available, record observed model/agent identities and usage scope. Keep requested settings distinct from observed execution. Unknown timestamps, versions, token counts and measurements remain explicitly unavailable.

## Execution modes

| Mode | Required behavior | Evaluation |
|---|---|---|
| Reference reconstruction | Recreate the specified source constructs, states and calculations | Compare only matched metric definitions and protocols |
| Fixed-panel assessment | Evaluate every mandatory source variant without changing its identity | Freeze scores before joining held-out labels |
| New-design extension | Apply permitted sequence or architecture changes after establishing controls | Compare with recalculated controls under matched conditions |

The workflow is: verify inputs → prepare references → generate permitted changes → model components → assemble the required construct → assess named states → freeze outputs → evaluate → report. Apply only the stages required by the selected task. Separate arm-generation runs require explicit construct assembly and head-to-target mapping.

## Execution records and outputs

`run.json` records execution identity, configuration/input links, actual stage status, methods, limitations and result location. `workflow.md` explains the executed protocol. Store run-specific code, input preparation and logs with that run. Use lifecycle values `queued`, `running`, `completed`, `failed`, `cancelled` or `partial`; record scientific readiness and unresolved endpoints separately.

`REPORT.md` states what was calculated, its outcome, eligibility decisions and remaining evidence gaps. `provenance.json` identifies the matching task/run/configuration and checksums of produced artifacts. Candidate IDs join sequences, structures, state registries, metrics and shortlists. Retain failed and excluded candidates with their reasons.

## Evaluation and acceptance

Each metric records candidate/state identity, method, value, unit, molecular scope, reference, sample count, uncertainty where applicable and the underlying calculation selection. Preserve native units and score direction. Define RMSD atom/fit selections; energy partner groups and reference states; correlation panels, ties and exclusions; and simulation sampling/convergence settings where used.

Classify comparisons as `MATCHED_PROTOCOL`, `RELATED_BASELINE` or `NOT_COMPARABLE`, with a reason. Changed constructs, states, methods or definitions require a qualified comparison. Published values are observations under source protocols; they are not universal passing thresholds.

Freeze candidate identities, scores and selection rules before held-out evaluation. A reference structure used as a design input cannot also support a blind structural-accuracy claim. Keep source measurements, new computations and experimental labels in separate fields. Supporting static metrics can guide screening; they do not reproduce a published PMF or trajectory observable.

Scientific acceptance requires the task's molecular calculations and retained evidence. Documentation, path checks and successful installation establish only the corresponding technical checks. Current implementation and execution coverage is recorded in [STATUS.md](STATUS.md).
