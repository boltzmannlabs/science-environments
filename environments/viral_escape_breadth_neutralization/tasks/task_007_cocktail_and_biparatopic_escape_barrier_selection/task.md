# Task: task_007_cocktail_and_biparatopic_escape_barrier_selection

**Antibody Cocktail and Biparatopic Escape-Barrier Selection**

## Description

Select an optimal pair of non-overlapping mAbs or VHHs (cocktail or biparatopic construct) that maximizes simultaneous escape barrier by minimizing shared DMS/EVEscape vulnerability sites.

## Target

**Domain Context:** Combination antiviral therapy design (cocktail vs. biparatopic VHH)\
**Evaluated Property / Endpoint:** Joint escape-site overlap minimization + simultaneous steric compatibility\
**Molecular Format:** Dual-antibody or biparatopic VHH–antigen ternary complex\
**Primary Reference / Dataset:** Bloom Lab multi-antibody DMS escape matrix + EVEscape viral fitness\
**Objective:** Find non-competing antibody pairs requiring >=2 independent viral mutations for escape

## Starting Inputs

- Load candidate antibody panel with individual epitope footprints and DMS/EVEscape vulnerability vectors.

## Design Constraints

- Verify zero steric clash in the ternary complex (Antigen + Binder A + Binder B) by 3D structural superposition/modeling.

## Evaluation Metrics

| Criterion | Measurements and Evidence | Evaluation Rule |
| --- | --- | --- |
| Escape barrier | Joint escape probability (min-max over single mutations) & shared escape-site count (target = 0) | Computed from DMS / EVEscape. |
| Ternary compatibility | Zero heavy-atom clash between Binder A and Binder B | Verified in 3D ternary model. |

Source references: Baum et al. (*Science* 2020) REGN-COV2 cocktail principle; Bloom Lab escape-calculator (2022–2025).

Computational reference: [task-specific benchmark](../../benchmark/definitions/task_007_cocktail_and_biparatopic_escape_barrier_selection/reference.md).

## Expected Output

**Format:** `viral_breadth_bundle`\
**Directory after execution:** `results/task_007_cocktail_and_biparatopic_escape_barrier_selection/<run_id>/`

- `run.json`: scientific configuration, input identities, tools, parameters and artifact paths.
- `report.md`: performed methods, calculated findings, comparison scope, limitations and artifact links.
- `candidates.csv`: complete candidate or record inventory with stable IDs and evaluation status.
- `shortlist.csv`: selected candidates or decisions with ranks and declared selection rule.
- `metrics.csv`: calculated measurements with metric definitions, units and evaluated population.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `provenance.json`: SHA-256 checksums for all produced artifacts linked to `task_id` and `run_id`.
- `raw/` and `structures/`: native tool outputs and predicted structures when structural methods are used.

For a completed run, retain methods and prepared inputs under `runs/task_007_cocktail_and_biparatopic_escape_barrier_selection/<run_id>/` and configuration under `config/tasks/task_007_cocktail_and_biparatopic_escape_barrier_selection/<run_id>.json`, following the [environment specification](../../ENVIRONMENT_SPEC.md).

## Important Instructions

- Include single-antibody baselines to quantify the exact escape-barrier gain of pairing.

## Repository traceability

- task_id: `task_007_cocktail_and_biparatopic_escape_barrier_selection`
- Environment: `viral_escape_breadth_neutralization`
- [Benchmark reference](../../benchmark/definitions/task_007_cocktail_and_biparatopic_escape_barrier_selection/reference.md)
- [Execution records](../../runs/task_007_cocktail_and_biparatopic_escape_barrier_selection/)
