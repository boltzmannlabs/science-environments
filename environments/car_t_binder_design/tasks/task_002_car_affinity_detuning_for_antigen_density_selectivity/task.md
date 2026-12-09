# Task: task_002_car_affinity_detuning_for_antigen_density_selectivity

**Rational CAR Binder Affinity Detuning for Antigen-Density Selectivity**

## Description

Design controlled CDR point mutations on an ultra-high-affinity parent binder (e.g., sub-nanomolar anti-HER2 or anti-EGFR scFv/VHH) to rationally weaken affinity into a target micromolar/mid-nanomolar window (e.g., +1.5 to +3.5 kcal/mol ddG) that discriminates high-density tumor cells from low-density healthy tissues.

## Target

**Target:** Human HER2 (ERBB2) & Human EGFR (Solid-Tumor High-Density vs. Normal-Epithelium Low-Density)\
**Reference Binders:** Anti-HER2 4D5 / Trastuzumab scFv ([PDB 1N8Z](https://www.rcsb.org/structure/1N8Z)) & Anti-EGFR Cetuximab scFv ([PDB 1YY9](https://www.rcsb.org/structure/1YY9))\
**Antibody Format:** scFv or VHH CAR ectodomain bound to tumor antigen\
**Objective:** Rationally weaken affinity into a calibrated +1.5 to +3.5 kcal/mol ddG window to spare low-antigen healthy tissues

## Starting Inputs

- Load high-affinity parent binder–antigen complex and target ddG window (+1.5 to +3.5 kcal/mol).

## Design Constraints

- Do not knock out binding completely (reject ddG > +5.0 kcal/mol or broken interface).
- Maintain binder monomer folding stability (folding ddG < +1.0 kcal/mol) and preserve original epitope.

## Evaluation Metrics

| Criterion | Measurements and Evidence | Evaluation Rule |
| --- | --- | --- |
| Window hit rate | Fraction of designed variants landing within target +1.5 to +3.5 kcal/mol ddG window | Evaluated with ensemble ddG predictors. |
| Stability & epitope | Folding ddG < +1.0 kcal/mol and >=85% native epitope contact retention | Prevents accidental unfolding or pose shift. |

Source references: Barden et al., *JITC* (2024, doi:10.1136/jitc-2024-010208); Liu et al., *Cancer Res* 75:3596 (2015).

Computational reference: [task-specific benchmark](../../benchmark/definitions/task_002_car_affinity_detuning_for_antigen_density_selectivity/reference.md).

## Expected Output

**Format:** `car_binder_bundle`\
**Directory after execution:** `results/task_002_car_affinity_detuning_for_antigen_density_selectivity/<run_id>/`

- `run.json`: scientific configuration, input identities, tools, parameters and artifact paths.
- `report.md`: performed methods, calculated findings, comparison scope, limitations and artifact links.
- `candidates.csv`: complete candidate or record inventory with stable IDs and evaluation status.
- `shortlist.csv`: selected candidates or decisions with ranks and declared selection rule.
- `metrics.csv`: calculated measurements with metric definitions, units and evaluated population.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `provenance.json`: SHA-256 checksums for all produced artifacts linked to `task_id` and `run_id`.
- `raw/` and `structures/`: native tool outputs and predicted structures when structural methods are used.

For a completed run, retain methods and prepared inputs under `runs/task_002_car_affinity_detuning_for_antigen_density_selectivity/<run_id>/` and configuration under `config/tasks/task_002_car_affinity_detuning_for_antigen_density_selectivity/<run_id>.json`, following the [environment specification](../../ENVIRONMENT_SPEC.md).

## Important Instructions

- Highlight that maximizing affinity is actively harmful for solid-tumor CAR targets expressed at low levels on normal epithelium.

## Repository traceability

- task_id: `task_002_car_affinity_detuning_for_antigen_density_selectivity`
- Environment: `car_t_binder_design`
- [Benchmark reference](../../benchmark/definitions/task_002_car_affinity_detuning_for_antigen_density_selectivity/reference.md)
- [Execution records](../../runs/task_002_car_affinity_detuning_for_antigen_density_selectivity/)
