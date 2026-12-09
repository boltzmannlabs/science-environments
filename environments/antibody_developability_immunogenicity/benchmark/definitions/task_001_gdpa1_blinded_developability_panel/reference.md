# Benchmark: Ginkgo GDPa1 / AbDev Blinded Multi-Endpoint Developability Benchmark

**Task ID:** `task_001_gdpa1_blinded_developability_panel`

**Task:** [Ginkgo GDPa1 / AbDev Blinded Multi-Endpoint Developability Benchmark](../../../tasks/task_001_gdpa1_blinded_developability_panel/task.md)

## Target and Published Comparison Scope

**Domain context:** Clinical-stage IgG1 mAb panel profiled on PROPHET-Ab. **Endpoint:** HIC, Tm, AC-SINS, HEK expression titer, PSR polyreactivity.

**Published dataset / anchor scope:** Ginkgo Datapoints GDPa1 (246 train/CV + 80 held-out AbDev test set).

## Paper-Reported Computational Results and Reference Anchors

**Primary Sources:** Ginkgo Datapoints AbDev Competition (2025; *mAbs*, Feb 2026); GDPa1 dataset (HuggingFace).

| Reference / Baseline | Metric / Anchor | Reported Scope / Value |
| --- | --- | --- |
| AbDev 2025/2026 top models (HIC) | Spearman rho | ~0.70 (strongest intrinsic endpoint) |
| AbDev 2025/2026 top models (AC-SINS) | Spearman rho | ~0.34 (challenging self-association endpoint) |
| AbDev 2025/2026 top models (PSR) | Spearman rho | ~0.36 (challenging polyreactivity endpoint) |
| AbDev 2025/2026 top models (Titer) | Spearman rho | ~0.31 (challenging expression endpoint) |

Paper-reported values remain strictly separate from newly computed run outputs. Populate `benchmark/evaluation/task_001_gdpa1_blinded_developability_panel/cross_run/` only after completed calculations produce comparable records.

## Metric Definitions and Comparison Rules

- Evaluate each of the five GDPa1 endpoints independently on the held-out split.
- Do not tune hyperparameters on the 80-antibody held-out test set.
