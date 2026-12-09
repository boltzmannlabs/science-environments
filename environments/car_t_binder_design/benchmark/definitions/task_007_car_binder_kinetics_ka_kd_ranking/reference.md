# Benchmark: CAR Binder Kinetic (k_a / k_d) and Functional-Threshold Ranking

**Task ID:** `task_007_car_binder_kinetics_ka_kd_ranking`

**Task:** [CAR Binder Kinetic (k_a / k_d) and Functional-Threshold Ranking](../../../tasks/task_007_car_binder_kinetics_ka_kd_ranking/task.md)

## Target and Published Comparison Scope

**Domain context:** Quantitative CAR binder mutation ranking. **Endpoint:** Signed Spearman rho against experimental affinity/kinetics and top-K identification of optimal functional-window variants.

**Published dataset / anchor scope:** Barden et al. (*JITC* 2024, doi:10.1136/jitc-2024-010208) + NbBench VHH affinity regression subsets.

## Paper-Reported Computational Results and Reference Anchors

**Primary Sources:** Barden et al., *JITC* (2024, doi:10.1136/jitc-2024-010208); *NbBench* (arXiv 2024–2025).

| Reference / Baseline | Metric / Anchor | Reported Scope / Value |
| --- | --- | --- |
| Barden et al. (JITC 2024) | Rational CAR design benchmark | Couples binding kinetics and low-but-non-zero tonic signaling to predict CAR-T potency |

Paper-reported values remain strictly separate from newly computed run outputs. Populate `benchmark/evaluation/task_007_car_binder_kinetics_ka_kd_ranking/cross_run/` only after completed calculations produce comparable records.

## Metric Definitions and Comparison Rules

- Report affinity correlation and functional-window recall as distinct metrics.
