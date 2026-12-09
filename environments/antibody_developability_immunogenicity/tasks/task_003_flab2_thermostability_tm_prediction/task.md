# Task: task_003_flab2_thermostability_tm_prediction

**FLAb2 Antibody Thermostability (Tm) Prediction Benchmark**

## Description

Evaluate zero-shot and supervised sequence/structure predictors on the FLAb2 thermostability (Tm / Fab melting temperature) benchmark subsets across diverse antibody families.

## Target

**Target:** Multi-Family Therapeutic & Engineered Antibody Fab/Fv Thermostability Cohort (FLAb2 Tm studies)\
**Evaluated Property / Endpoint:** Fab / Fv melting temperature Tm (deg C)\
**Reference Dataset:** FLAb2 Thermostability Benchmark (Gray Lab, Dec 2025)\
**Antibody Format:** Paired VH/VL antibodies\
**Objective:** Zero-shot and supervised thermostability ranking across antibody lineages

## Starting Inputs

- Load pinned FLAb2 thermostability CSVs with study provenance and exact train/test family splits.
- Number all sequences under IMGT and verify paired VH/VL completeness.

## Design Constraints

- Evaluate each study subset separately before computing macro-averaged metrics.
- Distinguish within-lineage mutant Tm ranking from cross-antibody Tm prediction.

## Evaluation Metrics

| Criterion | Measurements and Evidence | Evaluation Rule |
| --- | --- | --- |
| Per-study ranking | Signed Spearman rho and Pearson r | Computed per study and macro-averaged across studies. |
| Regression accuracy | RMSE and MAE (deg C) | Reported for supervised/calibrated models only. |

Source references: Chungyoun et al., *FLAb2* (bioRxiv, Dec 2025, doi:10.64898/2025.12.27.696706); *FLAb* (bioRxiv, Jan 2024).

Computational reference: [task-specific benchmark](../../benchmark/definitions/task_003_flab2_thermostability_tm_prediction/reference.md).

## Expected Output

**Format:** `antibody_developability_bundle`\
**Directory after execution:** `results/task_003_flab2_thermostability_tm_prediction/<run_id>/`

- `run.json`: scientific configuration, input identities, tools, parameters and artifact paths.
- `report.md`: performed methods, calculated findings, comparison scope, limitations and artifact links.
- `candidates.csv`: complete candidate or record inventory with stable IDs and evaluation status.
- `shortlist.csv`: selected candidates or decisions with ranks and declared selection rule.
- `metrics.csv`: calculated measurements with metric definitions, units and evaluated population.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `provenance.json`: SHA-256 checksums for all produced artifacts linked to `task_id` and `run_id`.
- `raw/` and `structures/`: native tool outputs and predicted structures when structural methods are used.

For a completed run, retain methods and prepared inputs under `runs/task_003_flab2_thermostability_tm_prediction/<run_id>/` and configuration under `config/tasks/task_003_flab2_thermostability_tm_prediction/<run_id>.json`, following the [environment specification](../../ENVIRONMENT_SPEC.md).

## Important Instructions

- Compare zero-shot PLMs (ESM-2, ProGen2, AntiBERTy), inverse folding (ProteinMPNN, ESM-IF), and physics/Rosetta baselines.

## Repository traceability

- task_id: `task_003_flab2_thermostability_tm_prediction`
- Environment: `antibody_developability_immunogenicity`
- [Benchmark reference](../../benchmark/definitions/task_003_flab2_thermostability_tm_prediction/reference.md)
- [Execution records](../../runs/task_003_flab2_thermostability_tm_prediction/)
