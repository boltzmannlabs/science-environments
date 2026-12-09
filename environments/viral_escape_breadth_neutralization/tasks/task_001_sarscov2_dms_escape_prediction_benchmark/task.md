# Task: task_001_sarscov2_dms_escape_prediction_benchmark

**SARS-CoV-2 RBD Deep Mutational Scanning (DMS) Escape Prediction**

## Description

Predict single-mutation antibody escape fractions across the SARS-CoV-2 Receptor Binding Domain (RBD) for diverse clinical mAbs (Class 1–4 epitopes) and benchmark against Jesse Bloom Lab experimental DMS maps.

## Target

**Domain Context:** SARS-CoV-2 RBD – clinical mAb complexes (Class 1–4)\
**Evaluated Property / Endpoint:** Per-mutation and per-site escape fraction correlation vs. experimental DMS\
**Molecular Format:** Paired mAb Fab/Fv + SARS-CoV-2 RBD\
**Primary Reference / Dataset:** Bloom Lab SARS-CoV-2 RBD DMS escape atlases (GitHub / Zenodo)\
**Objective:** Benchmark structure/ddG and PLM predictors on mutation-level viral escape

## Starting Inputs

- Load verified antibody–RBD complex structures and pinned Bloom Lab DMS escape CSVs (held out during scoring).

## Design Constraints

- Evaluate each antibody epitope class (Class 1, 2, 3, 4) separately to avoid masking class-specific failure modes.
- Report both mutation-level and site-level Spearman rho and top-10 escape-site recall.

## Evaluation Metrics

| Criterion | Measurements and Evidence | Evaluation Rule |
| --- | --- | --- |
| Mutation-level escape | Signed Spearman rho and AUROC (escape > 0.2) | Across all RBD single-point mutations per mAb. |
| Site-level escape | Site-sum Spearman rho and Recall@10 | Identifies dominant escape hotspots. |

Source references: Greaney et al. / Bloom Lab (*Cell Host & Microbe* 2021; *Nature* 2021–2024); Dadonaite et al. (*Cell* 2024).

Computational reference: [task-specific benchmark](../../benchmark/definitions/task_001_sarscov2_dms_escape_prediction_benchmark/reference.md).

## Expected Output

**Format:** `viral_breadth_bundle`\
**Directory after execution:** `results/task_001_sarscov2_dms_escape_prediction_benchmark/<run_id>/`

- `run.json`: scientific configuration, input identities, tools, parameters and artifact paths.
- `report.md`: performed methods, calculated findings, comparison scope, limitations and artifact links.
- `candidates.csv`: complete candidate or record inventory with stable IDs and evaluation status.
- `shortlist.csv`: selected candidates or decisions with ranks and declared selection rule.
- `metrics.csv`: calculated measurements with metric definitions, units and evaluated population.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `provenance.json`: SHA-256 checksums for all produced artifacts linked to `task_id` and `run_id`.
- `raw/` and `structures/`: native tool outputs and predicted structures when structural methods are used.

For a completed run, retain methods and prepared inputs under `runs/task_001_sarscov2_dms_escape_prediction_benchmark/<run_id>/` and configuration under `config/tasks/task_001_sarscov2_dms_escape_prediction_benchmark/<run_id>.json`, following the [environment specification](../../ENVIRONMENT_SPEC.md).

## Important Instructions

- Distinguish true escape (interface disruption with viable viral RBD expression) from viral-lethal mutations.

## Repository traceability

- task_id: `task_001_sarscov2_dms_escape_prediction_benchmark`
- Environment: `viral_escape_breadth_neutralization`
- [Benchmark reference](../../benchmark/definitions/task_001_sarscov2_dms_escape_prediction_benchmark/reference.md)
- [Execution records](../../runs/task_001_sarscov2_dms_escape_prediction_benchmark/)
