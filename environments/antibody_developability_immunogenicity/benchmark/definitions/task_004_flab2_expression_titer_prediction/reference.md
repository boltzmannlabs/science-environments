# Benchmark: FLAb2 Multi-Study Antibody Expression Titer Prediction

**Task ID:** `task_004_flab2_expression_titer_prediction`

**Task:** [FLAb2 Multi-Study Antibody Expression Titer Prediction](../../../tasks/task_004_flab2_expression_titer_prediction/task.md)

## Target and Published Comparison Scope

**Domain context:** Multi-family therapeutic antibody expression datasets. **Endpoint:** Purified expression titer (mg/L) or normalized enrichment.

**Published dataset / anchor scope:** FLAb2 expression benchmark subsets (Gray Lab, Dec 2025).

## Paper-Reported Computational Results and Reference Anchors

**Primary Sources:** Chungyoun et al., *FLAb2* (bioRxiv, Dec 2025); Jain et al. (2017).

| Reference / Baseline | Metric / Anchor | Reported Scope / Value |
| --- | --- | --- |
| FLAb2 / AbDev expression | Observed bottleneck | Expression titer remains among the hardest endpoints (Spearman ~0.31 cross-antibody) |

Paper-reported values remain strictly separate from newly computed run outputs. Populate `benchmark/evaluation/task_004_flab2_expression_titer_prediction/cross_run/` only after completed calculations produce comparable records.

## Metric Definitions and Comparison Rules

- Report single-lineage (e.g., Koenig G6) and multi-family clinical titers separately.
