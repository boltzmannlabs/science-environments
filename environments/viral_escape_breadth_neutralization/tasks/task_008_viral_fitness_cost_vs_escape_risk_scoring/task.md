# Task: task_008_viral_fitness_cost_vs_escape_risk_scoring

**Viral Fitness Cost vs. Antibody Escape Risk Integration**

## Description

Combine evolutionary viral fitness models (EVE / ESM-1v / DMS expression) with antibody–antigen interface ddG to prioritize realistic, replication-competent escape mutations over fitness-lethal mutations.

## Target

**Domain Context:** Biologically realistic viral escape forecasting\
**Evaluated Property / Endpoint:** Joint fitness-weighted escape AUROC on real circulating VOC mutations\
**Molecular Format:** Viral surface glycoprotein + antibody complex\
**Primary Reference / Dataset:** EVEscape (*Nature* 2023) + GISAID circulating variant benchmark splits\
**Objective:** Separate viable circulating escape mutations from lethal interface disruptions

## Starting Inputs

- Load antigen–antibody complex, pre-emergence viral MSA for fitness scoring, and temporally held-out circulating mutation list.

## Design Constraints

- Use only pre-cutoff viral sequences for evolutionary fitness estimation to prevent temporal leakage.

## Evaluation Metrics

| Criterion | Measurements and Evidence | Evaluation Rule |
| --- | --- | --- |
| Circulating escape prediction | AUROC and AUPRC for temporally held-out circulating escape mutations | Compared against ddG-only and fitness-only ablations. |

Source references: Thadani et al., *EVEscape* (*Nature* 2023); Bloom Lab RBD expression/ACE2 DMS.

Computational reference: [task-specific benchmark](../../benchmark/definitions/task_008_viral_fitness_cost_vs_escape_risk_scoring/reference.md).

## Expected Output

**Format:** `viral_breadth_bundle`\
**Directory after execution:** `results/task_008_viral_fitness_cost_vs_escape_risk_scoring/<run_id>/`

- `run.json`: scientific configuration, input identities, tools, parameters and artifact paths.
- `report.md`: performed methods, calculated findings, comparison scope, limitations and artifact links.
- `candidates.csv`: complete candidate or record inventory with stable IDs and evaluation status.
- `shortlist.csv`: selected candidates or decisions with ranks and declared selection rule.
- `metrics.csv`: calculated measurements with metric definitions, units and evaluated population.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `provenance.json`: SHA-256 checksums for all produced artifacts linked to `task_id` and `run_id`.
- `raw/` and `structures/`: native tool outputs and predicted structures when structural methods are used.

For a completed run, retain methods and prepared inputs under `runs/task_008_viral_fitness_cost_vs_escape_risk_scoring/<run_id>/` and configuration under `config/tasks/task_008_viral_fitness_cost_vs_escape_risk_scoring/<run_id>.json`, following the [environment specification](../../ENVIRONMENT_SPEC.md).

## Important Instructions

- Always report ddG-only, fitness-only, and combined-model ablations.

## Repository traceability

- task_id: `task_008_viral_fitness_cost_vs_escape_risk_scoring`
- Environment: `viral_escape_breadth_neutralization`
- [Benchmark reference](../../benchmark/definitions/task_008_viral_fitness_cost_vs_escape_risk_scoring/reference.md)
- [Execution records](../../runs/task_008_viral_fitness_cost_vs_escape_risk_scoring/)
