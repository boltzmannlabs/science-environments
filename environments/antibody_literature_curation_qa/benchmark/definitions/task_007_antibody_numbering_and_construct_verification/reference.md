# Benchmark: Antibody Numbering Crosswalk (IMGT / Kabat / Chothia) and Construct Audit

**Task ID:** `task_007_antibody_numbering_and_construct_verification`

**Task:** [Antibody Numbering Crosswalk (IMGT / Kabat / Chothia) and Construct Audit](../../../tasks/task_007_antibody_numbering_and_construct_verification/task.md)

## Target and Published Comparison Scope

**Domain context:** Foundational antibody sequence-to-structure hygiene. **Endpoint:** 100% residue-mapping accuracy and defect-detection F1.

**Published dataset / anchor scope:** IMGT / SAbDab / Thera-SAbDab verified sequences + synthetic/real defect panel.

## Paper-Reported Computational Results and Reference Anchors

**Primary Sources:** Lefranc et al., *IMGT* (*Dev Comp Immunol* 2003); Dunbar & Deane, *ANARCI* (*Bioinformatics* 2016).

| Reference / Baseline | Metric / Anchor | Reported Scope / Value |
| --- | --- | --- |
| ANARCI / IMGT | Reference standard | Deterministic variable-domain numbering and germline assignment |

Paper-reported values remain strictly separate from newly computed run outputs. Populate `benchmark/evaluation/task_007_antibody_numbering_and_construct_verification/cross_run/` only after completed calculations produce comparable records.

## Metric Definitions and Comparison Rules

- Any unresolved numbering failure must be flagged explicitly, never silently dropped.
