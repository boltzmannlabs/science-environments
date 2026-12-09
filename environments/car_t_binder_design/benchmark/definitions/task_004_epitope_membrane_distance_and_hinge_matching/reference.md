# Benchmark: Epitope Membrane-Proximity and CAR Hinge/Spacer Geometry Matching

**Task ID:** `task_004_epitope_membrane_distance_and_hinge_matching`

**Task:** [Epitope Membrane-Proximity and CAR Hinge/Spacer Geometry Matching](../../../tasks/task_004_epitope_membrane_distance_and_hinge_matching/task.md)

## Target and Published Comparison Scope

**Domain context:** Kinetic-segregation immunological synapse geometry for CAR-T activation. **Endpoint:** Predicted inter-membrane synapse span (nm) and optimal spacer-class match.

**Published dataset / anchor scope:** Published epitope-distance vs. spacer-length CAR benchmarks (e.g., ROR1, CD22, MUC1, HER2 proximal vs. distal epitopes).

## Paper-Reported Computational Results and Reference Anchors

**Primary Sources:** Hudecek et al. (*Cancer Immunol Res* 2015) ROR1 spacer tuning; Xiao et al. (*Nat Commun* 2022) synapse distance.

| Reference / Baseline | Metric / Anchor | Reported Scope / Value |
| --- | --- | --- |
| Kinetic segregation rule | Optimal synapse gap | ~13–15 nm inter-membrane distance excludes bulky CD45 phosphatase (~25–40 nm) to trigger TCR/CAR phosphorylation |

Paper-reported values remain strictly separate from newly computed run outputs. Populate `benchmark/evaluation/task_004_epitope_membrane_distance_and_hinge_matching/cross_run/` only after completed calculations produce comparable records.

## Metric Definitions and Comparison Rules

- Always document uncertainty in unresolved flexible juxtamembrane antigen stalks.
