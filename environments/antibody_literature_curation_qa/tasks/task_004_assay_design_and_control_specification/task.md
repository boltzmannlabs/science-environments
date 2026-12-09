# Task: task_004_assay_design_and_control_specification

**Therapeutic Antibody Assay Design and Control Specification**

## Description

Given a target biology profile and intended mechanism of action (blockade, agonism, ADCC, internalization, neutralization), specify an experimentally sound validation cascade with matched positive, negative, isotype and off-target controls.

## Target

**Domain Context:** Preclinical therapeutic antibody discovery planning\
**Evaluated Property / Endpoint:** Rubric-graded experimental design completeness and control validity\
**Molecular Format:** Structured assay plan JSON + Markdown rationale\
**Primary Reference / Dataset:** TxBench-Ab assay-design competency taxonomy (2025/2026)\
**Objective:** Evaluate scientific reasoning on assay selection, receptor density, Fc controls and readout validity

## Starting Inputs

- Load target biology briefs (soluble vs. membrane, multimeric state, mechanism, species).

## Design Constraints

- Every functional assay must specify target cell line/antigen state, matched isotype control, positive benchmark, and negative/knockout control.

## Evaluation Metrics

| Criterion | Measurements and Evidence | Evaluation Rule |
| --- | --- | --- |
| Design rubric score | Deterministic checklist accuracy across mechanism, controls and confounders | Graded per TxBench-Ab competency rules. |

Source references: TherapeuticsBench, *TxBench-Ab* (2025/2026); `research/antibody_design/research-notes.md`.

Computational reference: [task-specific benchmark](../../benchmark/definitions/task_004_assay_design_and_control_specification/reference.md).

## Expected Output

**Format:** `antibody_curation_qa_bundle`\
**Directory after execution:** `results/task_004_assay_design_and_control_specification/<run_id>/`

- `run.json`: scientific configuration, input identities, tools, parameters and artifact paths.
- `report.md`: performed methods, calculated findings, comparison scope, limitations and artifact links.
- `candidates.csv`: complete candidate or record inventory with stable IDs and evaluation status.
- `shortlist.csv`: selected candidates or decisions with ranks and declared selection rule.
- `metrics.csv`: calculated measurements with metric definitions, units and evaluated population.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `provenance.json`: SHA-256 checksums for all produced artifacts linked to `task_id` and `run_id`.
- `raw/` and `structures/`: native tool outputs and predicted structures when structural methods are used.

For a completed run, retain methods and prepared inputs under `runs/task_004_assay_design_and_control_specification/<run_id>/` and configuration under `config/tasks/task_004_assay_design_and_control_specification/<run_id>.json`, following the [environment specification](../../ENVIRONMENT_SPEC.md).

## Important Instructions

- Flag where binding assays alone are insufficient to establish functional mechanism.

## Repository traceability

- task_id: `task_004_assay_design_and_control_specification`
- Environment: `antibody_literature_curation_qa`
- [Benchmark reference](../../benchmark/definitions/task_004_assay_design_and_control_specification/reference.md)
- [Execution records](../../runs/task_004_assay_design_and_control_specification/)
