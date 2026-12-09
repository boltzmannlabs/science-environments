# Task: task_009_isotype_and_subclass_selection_audit

**IgG Subclass (IgG1/2/4) and Non-IgG Isotype (IgA/IgM) Selection Contract**

## Description

Given target biology, tissue compartment (systemic vs. mucosal), antigen valency and desired mechanism of action, execute a structured computational audit selecting and justifying the constant-region subclass/isotype (IgG1, IgG2, IgG4-S228P, IgA, IgM) and required hinge/J-chain stabilization edits.

## Target

**Domain Context:** Constant-region isotype selection and hinge-stabilization audit\
**Evaluated Property / Endpoint:** Mechanism-matched isotype contract + hinge/assembly liability audit\
**Molecular Format:** Full-length IgG1/2/4, monomeric/dimeric IgA, pentameric IgM\
**Primary Reference / Dataset:** Curated clinical therapeutic antibody isotype/mechanism registry (Thera-SAbDab)\
**Objective:** Prevent constant-region mechanism mismatches (e.g., IgG4 Fab-arm exchange without S228P, IgG2 disulfide heterogeneity)

## Starting Inputs

- Load target biology briefs (mechanism, mucosal vs. systemic exposure, receptor clustering need) and constant-region sequences.

## Design Constraints

- Explicitly verify Fab-arm exchange mitigation (S228P) for IgG4 and FcRn/half-life implications for IgA/IgM.
- Do not infer isotype from antigen sequence alone; tie every decision to declared mechanism.

## Evaluation Metrics

| Criterion | Measurements and Evidence | Evaluation Rule |
| --- | --- | --- |
| Decision accuracy | Match against clinical mechanism-to-isotype ground truth | Graded with explicit rubric. |
| Liability completeness | Identification of subclass-specific CMC/PK risks | IgG4 S228P, IgG2 A/B isomers, IgA/IgM short half-life. |

Source references: Vidarsson et al. (*Front Immunol* 2014) IgG subclasses; `research/antibody_design/research-notes.md` (isotype axis).

Computational reference: [task-specific benchmark](../../benchmark/definitions/task_009_isotype_and_subclass_selection_audit/reference.md).

## Expected Output

**Format:** `fc_engineering_bundle`\
**Directory after execution:** `results/task_009_isotype_and_subclass_selection_audit/<run_id>/`

- `run.json`: scientific configuration, input identities, tools, parameters and artifact paths.
- `report.md`: performed methods, calculated findings, comparison scope, limitations and artifact links.
- `candidates.csv`: complete candidate or record inventory with stable IDs and evaluation status.
- `shortlist.csv`: selected candidates or decisions with ranks and declared selection rule.
- `metrics.csv`: calculated measurements with metric definitions, units and evaluated population.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `provenance.json`: SHA-256 checksums for all produced artifacts linked to `task_id` and `run_id`.
- `raw/` and `structures/`: native tool outputs and predicted structures when structural methods are used.

For a completed run, retain methods and prepared inputs under `runs/task_009_isotype_and_subclass_selection_audit/<run_id>/` and configuration under `config/tasks/task_009_isotype_and_subclass_selection_audit/<run_id>.json`, following the [environment specification](../../ENVIRONMENT_SPEC.md).

## Important Instructions

- Treat isotype selection as a separate architectural decision from variable-domain affinity.

## Repository traceability

- task_id: `task_009_isotype_and_subclass_selection_audit`
- Environment: `fc_effector_pk_engineering`
- [Benchmark reference](../../benchmark/definitions/task_009_isotype_and_subclass_selection_audit/reference.md)
- [Execution records](../../runs/task_009_isotype_and_subclass_selection_audit/)
