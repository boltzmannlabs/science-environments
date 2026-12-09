# Benchmark: Cleavable vs. Non-Cleavable Linker and Payload Compatibility Audit

**Task ID:** `task_005_cleavable_vs_noncleavable_linker_matching`

**Task:** [Cleavable vs. Non-Cleavable Linker and Payload Compatibility Audit](../../../tasks/task_005_cleavable_vs_noncleavable_linker_matching/task.md)

## Target and Published Comparison Scope

**Domain context:** ADC linker-payload mechanism matching. **Endpoint:** Mechanism-matched linker selection + membrane permeability / bystander risk score.

**Published dataset / anchor scope:** Approved clinical ADC linker-payload registry (ADCdb: T-DM1, T-DXd, brentuximab vedotin, sacituzumab govitecan).

## Paper-Reported Computational Results and Reference Anchors

**Primary Sources:** Shen et al., *ADCdb* (*NAR* 2024); Su et al., *Acta Pharm Sin B* (2021) ADC linker chemistry.

| Reference / Baseline | Metric / Anchor | Reported Scope / Value |
| --- | --- | --- |
| T-DM1 (non-cleavable SMCC-DM1) | No bystander effect | Charged Lys-SMCC-DM1 catabolite cannot cross membranes; requires uniform high HER2 |
| T-DXd (cleavable GGFG-DXd, DAR 8) | Potent bystander effect | Membrane-permeable free DXd kills adjacent HER2-low tumor cells |

Paper-reported values remain strictly separate from newly computed run outputs. Populate `benchmark/evaluation/task_005_cleavable_vs_noncleavable_linker_matching/cross_run/` only after completed calculations produce comparable records.

## Metric Definitions and Comparison Rules

- Explicitly distinguish plasma stability risk from bystander efficacy.
