# Benchmark: Nanobody-Drug Conjugate (NDC) Site Selection and Paratope Protection

**Task ID:** `task_007_nanobody_drug_conjugate_site_engineering`

**Task:** [Nanobody-Drug Conjugate (NDC) Site Selection and Paratope Protection](../../../tasks/task_007_nanobody_drug_conjugate_site_engineering/task.md)

## Target and Published Comparison Scope

**Domain context:** Compact VHH nanobody-drug conjugate (NDC) for deep solid-tumor penetration. **Endpoint:** Conjugation-site distance from CDRs, VHH folding stability, and surface hydrophobicity/charge balance.

**Published dataset / anchor scope:** Published anti-HER2 / anti-EGFR / anti-MHC-II VHH-drug conjugate constructs.

## Paper-Reported Computational Results and Reference Anchors

**Primary Sources:** Fang et al. (*Angew Chem* 2016) sortase VHH conjugates; recent NDC solid-tumor engineering reviews (2023–2025).

| Reference / Baseline | Metric / Anchor | Reported Scope / Value |
| --- | --- | --- |
| C-terminal Cys / Sortase VHH | Standard NDC anchor | Positioned on the pole opposite the CDR1–3 paratope (~25–35 A away) |

Paper-reported values remain strictly separate from newly computed run outputs. Populate `benchmark/evaluation/task_007_nanobody_drug_conjugate_site_engineering/cross_run/` only after completed calculations produce comparable records.

## Metric Definitions and Comparison Rules

- Report unconjugated VHH and conjugated NDC surface descriptors side-by-side.
