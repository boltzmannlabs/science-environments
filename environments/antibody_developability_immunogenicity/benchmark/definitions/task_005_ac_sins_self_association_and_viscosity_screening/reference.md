# Benchmark: AC-SINS Self-Association and High-Concentration Viscosity Screening

**Task ID:** `task_005_ac_sins_self_association_and_viscosity_screening`

**Task:** [AC-SINS Self-Association and High-Concentration Viscosity Screening](../../../tasks/task_005_ac_sins_self_association_and_viscosity_screening/task.md)

## Target and Published Comparison Scope

**Domain context:** High-concentration subcutaneous therapeutic mAb formulation. **Endpoint:** AC-SINS delta-lambda-max (nm) and viscosity (cP at 150 mg/mL).

**Published dataset / anchor scope:** Jain 2017 AC-SINS, GDPa1 AC-SINS, and published clinical mAb viscosity panels.

## Paper-Reported Computational Results and Reference Anchors

**Primary Sources:** Jain et al. (*PNAS* 2017); GDPa1/AbDev (*mAbs* 2026); Sharma et al. (*PNAS* 2014) Fv charge/viscosity rules.

| Reference / Baseline | Metric / Anchor | Reported Scope / Value |
| --- | --- | --- |
| GDPa1 AC-SINS benchmark | Spearman rho | ~0.34 for top 2025/2026 models |
| Clinical viscosity threshold | Formulation risk | >20 cP at 150 mg/mL flags subcutaneous delivery risk |

Paper-reported values remain strictly separate from newly computed run outputs. Populate `benchmark/evaluation/task_005_ac_sins_self_association_and_viscosity_screening/cross_run/` only after completed calculations produce comparable records.

## Metric Definitions and Comparison Rules

- State exact protonation pH and ionic strength assumptions for all electrostatic descriptors.
