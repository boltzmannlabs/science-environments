# Benchmark: Viral Fitness Cost vs. Antibody Escape Risk Integration

**Task ID:** `task_008_viral_fitness_cost_vs_escape_risk_scoring`

**Task:** [Viral Fitness Cost vs. Antibody Escape Risk Integration](../../../tasks/task_008_viral_fitness_cost_vs_escape_risk_scoring/task.md)

## Target and Published Comparison Scope

**Domain context:** Biologically realistic viral escape forecasting. **Endpoint:** Joint fitness-weighted escape AUROC on real circulating VOC mutations.

**Published dataset / anchor scope:** EVEscape (*Nature* 2023) + GISAID circulating variant benchmark splits.

## Paper-Reported Computational Results and Reference Anchors

**Primary Sources:** Thadani et al., *EVEscape* (*Nature* 2023); Bloom Lab RBD expression/ACE2 DMS.

| Reference / Baseline | Metric / Anchor | Reported Scope / Value |
| --- | --- | --- |
| EVEscape ablation (Nature 2023) | Component synergy | Combining evolutionary fitness + accessibility + dissimilarity outperforms any single term |

Paper-reported values remain strictly separate from newly computed run outputs. Populate `benchmark/evaluation/task_008_viral_fitness_cost_vs_escape_risk_scoring/cross_run/` only after completed calculations produce comparable records.

## Metric Definitions and Comparison Rules

- Enforce strict temporal cutoffs for all viral sequence databases.
