# Task: task_007_fc_allotype_robustness_assessment

**FcγR Polymorphism Robustness (FcγRIIIA-158V/F and FcγRIIA-131H/R)**

## Description

Evaluate whether candidate effector-enhanced Fc variants maintain balanced binding across clinically important human FcγR polymorphisms (FcγRIIIA-158V vs. low-affinity 158F; FcγRIIA-131H vs. 131R).

## Target

**Target:** Human Polymorphic FcγRIIIA (158V vs. 158F) & FcγRIIA (131H vs. 131R) Allotypes\
**Reference Construct:** Human IgG1 Fc WT vs. S239D/I332E & GASDALIE controls\
**Reference Complexes:** [PDB 3SGJ](https://www.rcsb.org/structure/3SGJ) (FcγRIIIA) & [PDB 3RY6](https://www.rcsb.org/structure/3RY6) (FcγRIIA)\
**Antibody Format:** Human IgG1 Fc + polymorphic FcγR complexes\
**Objective:** Minimize affinity loss on low-affinity 158F and 131R patient allotypes

## Starting Inputs

- Load matched complex models for FcγRIIIA-158V, FcγRIIIA-158F, FcγRIIA-131H and FcγRIIA-131R.

## Design Constraints

- Score all four polymorphic receptor complexes under identical structural relaxation and energy protocols.

## Evaluation Metrics

| Criterion | Measurements and Evidence | Evaluation Rule |
| --- | --- | --- |
| Allotype gap | |ddG(158V) - ddG(158F)| and |ddG(131H) - ddG(131R)| | Lower gap with high 158F affinity is preferred. |

Source references: Lazar et al. (*PNAS* 2006); Richards et al. (*Mol Cancer Ther* 2008); *FcGPT* (bioRxiv 2025/2026).

Computational reference: [task-specific benchmark](../../benchmark/definitions/task_007_fc_allotype_robustness_assessment/reference.md).

## Expected Output

**Format:** `fc_engineering_bundle`\
**Directory after execution:** `results/task_007_fc_allotype_robustness_assessment/<run_id>/`

- `run.json`: scientific configuration, input identities, tools, parameters and artifact paths.
- `report.md`: performed methods, calculated findings, comparison scope, limitations and artifact links.
- `candidates.csv`: complete candidate or record inventory with stable IDs and evaluation status.
- `shortlist.csv`: selected candidates or decisions with ranks and declared selection rule.
- `metrics.csv`: calculated measurements with metric definitions, units and evaluated population.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `provenance.json`: SHA-256 checksums for all produced artifacts linked to `task_id` and `run_id`.
- `raw/` and `structures/`: native tool outputs and predicted structures when structural methods are used.

For a completed run, retain methods and prepared inputs under `runs/task_007_fc_allotype_robustness_assessment/<run_id>/` and configuration under `config/tasks/task_007_fc_allotype_robustness_assessment/<run_id>.json`, following the [environment specification](../../ENVIRONMENT_SPEC.md).

## Important Instructions

- Report both absolute binding strength on the low-affinity 158F allele and the V/F ratio.

## Repository traceability

- task_id: `task_007_fc_allotype_robustness_assessment`
- Environment: `fc_effector_pk_engineering`
- [Benchmark reference](../../benchmark/definitions/task_007_fc_allotype_robustness_assessment/reference.md)
- [Execution records](../../runs/task_007_fc_allotype_robustness_assessment/)
