# Benchmark: Rational CAR Binder Affinity Detuning for Antigen-Density Selectivity

**Task ID:** `task_002_car_affinity_detuning_for_antigen_density_selectivity`

**Task:** [Rational CAR Binder Affinity Detuning for Antigen-Density Selectivity](../../../tasks/task_002_car_affinity_detuning_for_antigen_density_selectivity/task.md)

## Target and Published Comparison Scope

**Domain context:** On-target/off-tumor toxicity mitigation via affinity tuning. **Endpoint:** Controlled positive ddG shift (+1.5 to +3.5 kcal/mol) without abolishing binding or destabilizing fold.

**Published dataset / anchor scope:** Barden et al. (*JITC* 2024) rational CAR affinity/tonic panel + Liu et al. (*Cancer Res* 2015) HER2/EGFR affinity-tuned CAR series.

## Paper-Reported Computational Results and Reference Anchors

**Primary Sources:** Barden et al., *JITC* (2024, doi:10.1136/jitc-2024-010208); Liu et al., *Cancer Res* 75:3596 (2015).

| Reference / Baseline | Metric / Anchor | Reported Scope / Value |
| --- | --- | --- |
| HER2 4D5 affinity-tuned CAR series | Density-selectivity benchmark | Detuning from ~0.3 nM to ~10–1000 nM spares low-HER2 normal cells while killing HER2-high tumors |
| Barden et al. (JITC 2024) | Affinity + tonic coupling | Demonstrates rational tuning of k_a/k_d and low-but-non-zero tonic threshold |

Paper-reported values remain strictly separate from newly computed run outputs. Populate `benchmark/evaluation/task_002_car_affinity_detuning_for_antigen_density_selectivity/cross_run/` only after completed calculations produce comparable records.

## Metric Definitions and Comparison Rules

- Report predicted ddG distributions and ensemble uncertainty across at least two independent ddG methods.
