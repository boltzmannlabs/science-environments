# Benchmark: CH2 Domain Thermostability Repair for Effector-Engineered Fc Variants

**Task ID:** `task_008_fc_thermostability_ch2_repair`

**Task:** [CH2 Domain Thermostability Repair for Effector-Engineered Fc Variants](../../../tasks/task_008_fc_thermostability_ch2_repair/task.md)

## Target and Published Comparison Scope

**Domain context:** CMC stability rescue of engineered IgG1 Fc domains. **Endpoint:** CH2 unfolding ddG / Tm recovery without disrupting engineered FcγR or FcRn activity.

**Published dataset / anchor scope:** Published CH2-stabilized Fc variants (e.g., R292C/V302C disulfide, L242C/K334C, ThermoMPNN/FoldX Fc stability panels).

## Paper-Reported Computational Results and Reference Anchors

**Primary Sources:** Gong et al. (*J Biol Chem* 2009) CH2 disulfide stabilization; Majumdar et al. (*mAbs* 2015) YTE stability.

| Reference / Baseline | Metric / Anchor | Reported Scope / Value |
| --- | --- | --- |
| YTE / DLE parents | Baseline CH2 Tm | Typically drops ~5–10 deg C below WT IgG1 CH2 (~71 deg C) |
| R292C/V302C (engineered S–S) | Stability benchmark | Raises CH2 Tm by ~8–15 deg C |

Paper-reported values remain strictly separate from newly computed run outputs. Populate `benchmark/evaluation/task_008_fc_thermostability_ch2_repair/cross_run/` only after completed calculations produce comparable records.

## Metric Definitions and Comparison Rules

- Separate covalent disulfide stabilization candidates from non-covalent packing mutations.
