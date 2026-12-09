# Benchmark: Influenza HA Stem Group 1 + Group 2 Broadly Neutralizing Design

**Task ID:** `task_004_influenza_ha_stem_broadly_neutralizing_design`

**Task:** [Influenza HA Stem Group 1 + Group 2 Broadly Neutralizing Design](../../../tasks/task_004_influenza_ha_stem_broadly_neutralizing_design/task.md)

## Target and Published Comparison Scope

**Domain context:** Conserved Influenza HA stem cross-group breadth. **Endpoint:** Multi-subtype interface energy & geometric compatibility across H1/H5/H3/H7 (including Group 2 N38 glycan clash avoidance).

**Published dataset / anchor scope:** Published HA stem bnAb complexes (FI6v3, CR9114, MEDI8852, SD36/SD38 VHHs) + Bloom Lab HA DMS.

## Paper-Reported Computational Results and Reference Anchors

**Primary Sources:** Corti et al. (*Science* 2011) FI6; Dreyfus et al. (*Science* 2012) CR9114; Laursen et al. (*Science* 2018) VHH SD36/SD38.

| Reference / Baseline | Metric / Anchor | Reported Scope / Value |
| --- | --- | --- |
| CR9114 / FI6v3 / SD36-SD38 | Cross-group benchmarks | Reference pan-influenza HA stem mAbs and multidomain VHHs |

Paper-reported values remain strictly separate from newly computed run outputs. Populate `benchmark/evaluation/task_004_influenza_ha_stem_broadly_neutralizing_design/cross_run/` only after completed calculations produce comparable records.

## Metric Definitions and Comparison Rules

- Glycan coordinates and protonation/modeling assumptions must be recorded in `run.json`.
