# Benchmark: Antibody Cocktail and Biparatopic Escape-Barrier Selection

**Task ID:** `task_007_cocktail_and_biparatopic_escape_barrier_selection`

**Task:** [Antibody Cocktail and Biparatopic Escape-Barrier Selection](../../../tasks/task_007_cocktail_and_biparatopic_escape_barrier_selection/task.md)

## Target and Published Comparison Scope

**Domain context:** Combination antiviral therapy design (cocktail vs. biparatopic VHH). **Endpoint:** Joint escape-site overlap minimization + simultaneous steric compatibility.

**Published dataset / anchor scope:** Bloom Lab multi-antibody DMS escape matrix + EVEscape viral fitness.

## Paper-Reported Computational Results and Reference Anchors

**Primary Sources:** Baum et al. (*Science* 2020) REGN-COV2 cocktail principle; Bloom Lab escape-calculator (2022–2025).

| Reference / Baseline | Metric / Anchor | Reported Scope / Value |
| --- | --- | --- |
| Non-overlapping cocktail rule | Escape barrier | Requires >=2 simultaneous viable mutations when escape footprints are disjoint |

Paper-reported values remain strictly separate from newly computed run outputs. Populate `benchmark/evaluation/task_007_cocktail_and_biparatopic_escape_barrier_selection/cross_run/` only after completed calculations produce comparable records.

## Metric Definitions and Comparison Rules

- Verify both structural non-competition and mutational non-overlap.
