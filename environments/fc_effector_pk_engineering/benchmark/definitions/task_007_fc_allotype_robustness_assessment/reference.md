# Benchmark: FcγR Polymorphism Robustness (FcγRIIIA-158V/F and FcγRIIA-131H/R)

**Task ID:** `task_007_fc_allotype_robustness_assessment`

**Task:** [FcγR Polymorphism Robustness (FcγRIIIA-158V/F and FcγRIIA-131H/R)](../../../tasks/task_007_fc_allotype_robustness_assessment/task.md)

## Target and Published Comparison Scope

**Domain context:** Patient-population-agnostic effector function engineering. **Endpoint:** Allotype affinity ratio (158V/158F and 131H/131R).

**Published dataset / anchor scope:** Published polymorphic FcγR binding panels + FcGPT allotype-resolved DMS data.

## Paper-Reported Computational Results and Reference Anchors

**Primary Sources:** Lazar et al. (*PNAS* 2006); Richards et al. (*Mol Cancer Ther* 2008); *FcGPT* (bioRxiv 2025/2026).

| Reference / Baseline | Metric / Anchor | Reported Scope / Value |
| --- | --- | --- |
| WT IgG1 | Allotype gap | ~3–5x weaker binding to FcγRIIIA-158F vs. 158V |
| GASDALIE / S239D-I332E | Enhanced 158F control | Substantially rescues 158F binding |

Paper-reported values remain strictly separate from newly computed run outputs. Populate `benchmark/evaluation/task_007_fc_allotype_robustness_assessment/cross_run/` only after completed calculations produce comparable records.

## Metric Definitions and Comparison Rules

- Do not average across allotypes; report 158V, 158F, 131H and 131R individually.
