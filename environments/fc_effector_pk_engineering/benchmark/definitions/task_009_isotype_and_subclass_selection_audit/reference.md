# Benchmark: IgG Subclass (IgG1/2/4) and Non-IgG Isotype (IgA/IgM) Selection Contract

**Task ID:** `task_009_isotype_and_subclass_selection_audit`

**Task:** [IgG Subclass (IgG1/2/4) and Non-IgG Isotype (IgA/IgM) Selection Contract](../../../tasks/task_009_isotype_and_subclass_selection_audit/task.md)

## Target and Published Comparison Scope

**Domain context:** Constant-region isotype selection and hinge-stabilization audit. **Endpoint:** Mechanism-matched isotype contract + hinge/assembly liability audit.

**Published dataset / anchor scope:** Curated clinical therapeutic antibody isotype/mechanism registry (Thera-SAbDab).

## Paper-Reported Computational Results and Reference Anchors

**Primary Sources:** Vidarsson et al. (*Front Immunol* 2014) IgG subclasses; `research/antibody_design/research-notes.md` (isotype axis).

| Reference / Baseline | Metric / Anchor | Reported Scope / Value |
| --- | --- | --- |
| IgG4-S228P | Clinical standard | Prevents Fab-arm exchange in vivo while minimizing Fc effector function |
| IgG1 vs. IgA/IgM | Mechanism & PK trade-off | IgA/IgM provide mucosal transport & high avidity but lack FcRn recycling |

Paper-reported values remain strictly separate from newly computed run outputs. Populate `benchmark/evaluation/task_009_isotype_and_subclass_selection_audit/cross_run/` only after completed calculations produce comparable records.

## Metric Definitions and Comparison Rules

- Every isotype recommendation must cite target location, required effector mechanism, and CMC/PK constraints.
