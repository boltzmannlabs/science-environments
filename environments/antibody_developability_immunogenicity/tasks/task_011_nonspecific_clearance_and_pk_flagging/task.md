# Task: task_011_nonspecific_clearance_and_pk_flagging

**Non-Specific Clearance and Pharmacokinetic (PK) Liability Flagging**

## Description

Predict abnormal non-specific systemic clearance in cynomolgus monkey and human clinical mAbs from Fv electrostatic charge, pI extremes, hydrophobicity and polyreactivity descriptors.

## Target

**Target:** Clinical & Cynomolgus Linear-Clearance mAb Cohort (fast-clearance control: briakinumab; normal-clearance control: ustekinumab, trastuzumab)\
**Evaluated Property / Endpoint:** Systemic linear clearance CL (mL/day/kg) independent of TMDD\
**Reference Dataset:** FLAb2 PK subset + Sharma et al. (*PNAS* 2014) & Avery et al. (*mAbs* 2018) PK panels\
**Antibody Format:** Paired VH/VL IgG1 / IgG2 / IgG4\
**Objective:** Flag antibodies at risk of rapid non-specific clearance from Fv charge, pI and hydrophobicity

## Starting Inputs

- Load clinical/NHP mAb sequences with linear clearance values (excluding TMDD-dominated doses).

## Design Constraints

- Record IgG subclass and FcRn mutations separately so FcRn effects do not confound Fv-driven clearance.

## Evaluation Metrics

| Criterion | Measurements and Evidence | Evaluation Rule |
| --- | --- | --- |
| Clearance ranking | Signed Spearman rho against CL (mL/day/kg) | Stratified by species (human vs. cyno). |
| Fast-clearance triage | AUROC and specificity at 80% sensitivity | Binary fast-clearance threshold. |

Source references: FLAb2 PK subset (bioRxiv, Dec 2025); Sharma et al. (*PNAS* 2014); Avery et al. (*mAbs* 2018).

Computational reference: [task-specific benchmark](../../benchmark/definitions/task_011_nonspecific_clearance_and_pk_flagging/reference.md).

## Expected Output

**Format:** `antibody_developability_bundle`\
**Directory after execution:** `results/task_011_nonspecific_clearance_and_pk_flagging/<run_id>/`

- `run.json`: scientific configuration, input identities, tools, parameters and artifact paths.
- `report.md`: performed methods, calculated findings, comparison scope, limitations and artifact links.
- `candidates.csv`: complete candidate or record inventory with stable IDs and evaluation status.
- `shortlist.csv`: selected candidates or decisions with ranks and declared selection rule.
- `metrics.csv`: calculated measurements with metric definitions, units and evaluated population.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `provenance.json`: SHA-256 checksums for all produced artifacts linked to `task_id` and `run_id`.
- `raw/` and `structures/`: native tool outputs and predicted structures when structural methods are used.

For a completed run, retain methods and prepared inputs under `runs/task_011_nonspecific_clearance_and_pk_flagging/<run_id>/` and configuration under `config/tasks/task_011_nonspecific_clearance_and_pk_flagging/<run_id>.json`, following the [environment specification](../../ENVIRONMENT_SPEC.md).

## Important Instructions

- Distinguish Fv-driven non-specific clearance from FcRn-mediated half-life extension.

## Repository traceability

- task_id: `task_011_nonspecific_clearance_and_pk_flagging`
- Environment: `antibody_developability_immunogenicity`
- [Benchmark reference](../../benchmark/definitions/task_011_nonspecific_clearance_and_pk_flagging/reference.md)
- [Execution records](../../runs/task_011_nonspecific_clearance_and_pk_flagging/)
