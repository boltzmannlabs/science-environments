# Task: task_004_flab2_expression_titer_prediction

**FLAb2 Multi-Study Antibody Expression Titer Prediction**

## Description

Benchmark sequence and structure models on multi-study mammalian (HEK/CHO) antibody expression titer datasets in FLAb2 beyond single-lineage enrichment.

## Target

**Target:** Multi-Family Therapeutic Antibody Mammalian Expression Cohort (HEK293 / CHO titers in FLAb2)\
**Evaluated Property / Endpoint:** Purified expression titer (mg/L) and normalized expression enrichment\
**Reference Dataset:** FLAb2 Expression Benchmark Subsets (Gray Lab, Dec 2025) + Jain et al. (2017)\
**Antibody Format:** Paired VH/VL IgG constructs\
**Objective:** Predict mammalian expression yield and triage bottom-20% low expressors

## Starting Inputs

- Load pinned FLAb2 expression CSVs with host system (HEK293 vs CHO) and assay units.

## Design Constraints

- Keep HEK and CHO datasets stratified; do not merge unnormalized mg/L values across expression systems.
- Declare score sign convention before computing correlations.

## Evaluation Metrics

| Criterion | Measurements and Evidence | Evaluation Rule |
| --- | --- | --- |
| Rank agreement | Signed Spearman rho and Kendall tau | Per study and macro-averaged. |
| Low-expressor filtering | AUROC for bottom-20% expressors | Measures practical developability triage utility. |

Source references: Chungyoun et al., *FLAb2* (bioRxiv, Dec 2025); Jain et al. (2017).

Computational reference: [task-specific benchmark](../../benchmark/definitions/task_004_flab2_expression_titer_prediction/reference.md).

## Expected Output

**Format:** `antibody_developability_bundle`\
**Directory after execution:** `results/task_004_flab2_expression_titer_prediction/<run_id>/`

- `run.json`: scientific configuration, input identities, tools, parameters and artifact paths.
- `report.md`: performed methods, calculated findings, comparison scope, limitations and artifact links.
- `candidates.csv`: complete candidate or record inventory with stable IDs and evaluation status.
- `shortlist.csv`: selected candidates or decisions with ranks and declared selection rule.
- `metrics.csv`: calculated measurements with metric definitions, units and evaluated population.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `provenance.json`: SHA-256 checksums for all produced artifacts linked to `task_id` and `run_id`.
- `raw/` and `structures/`: native tool outputs and predicted structures when structural methods are used.

For a completed run, retain methods and prepared inputs under `runs/task_004_flab2_expression_titer_prediction/<run_id>/` and configuration under `config/tasks/task_004_flab2_expression_titer_prediction/<run_id>.json`, following the [environment specification](../../ENVIRONMENT_SPEC.md).

## Important Instructions

- Explicitly note that expression prediction does not guarantee retained antigen binding.

## Repository traceability

- task_id: `task_004_flab2_expression_titer_prediction`
- Environment: `antibody_developability_immunogenicity`
- [Benchmark reference](../../benchmark/definitions/task_004_flab2_expression_titer_prediction/reference.md)
- [Execution records](../../runs/task_004_flab2_expression_titer_prediction/)
