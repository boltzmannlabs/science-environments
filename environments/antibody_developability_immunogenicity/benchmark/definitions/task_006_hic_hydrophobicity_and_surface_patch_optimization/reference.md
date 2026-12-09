# Benchmark: HIC Hydrophobicity Prediction and Surface Patch Repair

**Task ID:** `task_006_hic_hydrophobicity_and_surface_patch_optimization`

**Task:** [HIC Hydrophobicity Prediction and Surface Patch Repair](../../../tasks/task_006_hic_hydrophobicity_and_surface_patch_optimization/task.md)

## Target and Published Comparison Scope

**Domain context:** Therapeutic mAb hydrophobicity and aggregation risk. **Endpoint:** HIC retention time (min) and 3D hydrophobic patch area (PSH / SAP).

**Published dataset / anchor scope:** GDPa1 HIC + Jain 2017 HIC clinical panels.

## Paper-Reported Computational Results and Reference Anchors

**Primary Sources:** GDPa1/AbDev (*mAbs* 2026); Jain et al. (*PNAS* 2017); Raybould et al. TAP (*PNAS* 2019).

| Reference / Baseline | Metric / Anchor | Reported Scope / Value |
| --- | --- | --- |
| GDPa1 HIC benchmark | Spearman rho | ~0.70 (highest predictability among AbDev endpoints) |
| TAP PSH guideline | 3D hydrophobic patch | Amber/red thresholds calibrated on clinical-stage therapeutics |

Paper-reported values remain strictly separate from newly computed run outputs. Populate `benchmark/evaluation/task_006_hic_hydrophobicity_and_surface_patch_optimization/cross_run/` only after completed calculations produce comparable records.

## Metric Definitions and Comparison Rules

- Report HIC retention prediction and mutational repair outcomes in separate metric tables.
