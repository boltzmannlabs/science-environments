# Benchmark: Aglycosylated Fc Stabilization and Receptor-Engagement Engineering

**Task ID:** `task_006_aglycosylated_fc_stability_and_receptor_retention`

**Task:** [Aglycosylated Fc Stabilization and Receptor-Engagement Engineering](../../../tasks/task_006_aglycosylated_fc_stability_and_receptor_retention/task.md)

## Target and Published Comparison Scope

**Domain context:** Aglycosylated IgG1 Fc (N297A/Q/G or T299A) engineering. **Endpoint:** CH2 thermal stability recovery and selective FcγR binding without N297 glycan.

**Published dataset / anchor scope:** Published aglycosylated Fc variants (e.g., 299A-IYG, S298G/T299A, Jung et al. / Georgiou lab panels).

## Paper-Reported Computational Results and Reference Anchors

**Primary Sources:** Jung et al., *PNAS* 107:604 (2010); Sazinsky et al., *PNAS* 105:20167 (2008); *FcGPT* aglycosylated scaffold notes (2025/2026).

| Reference / Baseline | Metric / Anchor | Reported Scope / Value |
| --- | --- | --- |
| N297A / N297G | Unstabilized control | Drops CH2 Tm by ~8–10 deg C and abolishes most FcγR binding |
| T299A / S298G-T299A / 299A-IYG | Engineered aglycosylated | Restores selective FcγR engagement without N-glycan |

Paper-reported values remain strictly separate from newly computed run outputs. Populate `benchmark/evaluation/task_006_aglycosylated_fc_stability_and_receptor_retention/cross_run/` only after completed calculations produce comparable records.

## Metric Definitions and Comparison Rules

- Always compare against both glycosylated WT and unstabilized N297A controls.
