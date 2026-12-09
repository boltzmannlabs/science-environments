# Benchmark: FLAb2 Antibody Thermostability (Tm) Prediction Benchmark

**Task ID:** `task_003_flab2_thermostability_tm_prediction`

**Task:** [FLAb2 Antibody Thermostability (Tm) Prediction Benchmark](../../../tasks/task_003_flab2_thermostability_tm_prediction/task.md)

## Target and Published Comparison Scope

**Domain context:** Multi-study therapeutic and engineered antibody Tm datasets. **Endpoint:** Fab / Fv melting temperature Tm (deg C).

**Published dataset / anchor scope:** FLAb2 thermostability benchmark (Gray Lab, Dec 2025).

## Paper-Reported Computational Results and Reference Anchors

**Primary Sources:** Chungyoun et al., *FLAb2* (bioRxiv, Dec 2025, doi:10.64898/2025.12.27.696706); *FLAb* (bioRxiv, Jan 2024).

| Reference / Baseline | Metric / Anchor | Reported Scope / Value |
| --- | --- | --- |
| FLAb2 (2025) | Benchmark scale | >4M antibodies across 32 studies, 7 properties, 30+ models |
| Zero-shot PLM baseline | Thermostability trend | Modest within-family rank correlation; limited cross-study generalization |

Paper-reported values remain strictly separate from newly computed run outputs. Populate `benchmark/evaluation/task_003_flab2_thermostability_tm_prediction/cross_run/` only after completed calculations produce comparable records.

## Metric Definitions and Comparison Rules

- Never pool raw Tm measurements from incompatible DSC/DSF protocols without study stratification.
