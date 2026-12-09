# Benchmark: SARS-CoV-2 RBD Deep Mutational Scanning (DMS) Escape Prediction

**Task ID:** `task_001_sarscov2_dms_escape_prediction_benchmark`

**Task:** [SARS-CoV-2 RBD Deep Mutational Scanning (DMS) Escape Prediction](../../../tasks/task_001_sarscov2_dms_escape_prediction_benchmark/task.md)

## Target and Published Comparison Scope

**Domain context:** SARS-CoV-2 RBD – clinical mAb complexes (Class 1–4). **Endpoint:** Per-mutation and per-site escape fraction correlation vs. experimental DMS.

**Published dataset / anchor scope:** Bloom Lab SARS-CoV-2 RBD DMS escape atlases (GitHub / Zenodo).

## Paper-Reported Computational Results and Reference Anchors

**Primary Sources:** Greaney et al. / Bloom Lab (*Cell Host & Microbe* 2021; *Nature* 2021–2024); Dadonaite et al. (*Cell* 2024).

| Reference / Baseline | Metric / Anchor | Reported Scope / Value |
| --- | --- | --- |
| Bloom Lab RBD DMS | Experimental ground truth | Comprehensive single-mutation escape fractions for >100 clinical & convalescent mAbs |

Paper-reported values remain strictly separate from newly computed run outputs. Populate `benchmark/evaluation/task_001_sarscov2_dms_escape_prediction_benchmark/cross_run/` only after completed calculations produce comparable records.

## Metric Definitions and Comparison Rules

- Never use DMS labels as input features during zero-shot prediction.
