# Benchmark: Polyreactivity (PSR / BVP / ELISA) Non-Specificity Prediction

**Task ID:** `task_007_psr_polyreactivity_and_offtarget_risk_prediction`

**Task:** [Polyreactivity (PSR / BVP / ELISA) Non-Specificity Prediction](../../../tasks/task_007_psr_polyreactivity_and_offtarget_risk_prediction/task.md)

## Target and Published Comparison Scope

**Domain context:** Non-specific binding and fast-clearance risk in therapeutic mAbs. **Endpoint:** PSR score, BVP ELISA, DNA/insulin polyreactivity.

**Published dataset / anchor scope:** Jain 2017 PSR/BVP + GDPa1 PSR + FLAb2 polyreactivity studies.

## Paper-Reported Computational Results and Reference Anchors

**Primary Sources:** FLAb2 (bioRxiv, Dec 2025); GDPa1/AbDev (*mAbs* 2026); Jain et al. (*PNAS* 2017).

| Reference / Baseline | Metric / Anchor | Reported Scope / Value |
| --- | --- | --- |
| GDPa1 PSR benchmark | Spearman rho | ~0.36 across top 2025/2026 submissions |
| Jain 2017 PSR cutoff | Clinical red flag | PSR > 0.27 flags elevated polyreactivity risk |

Paper-reported values remain strictly separate from newly computed run outputs. Populate `benchmark/evaluation/task_007_psr_polyreactivity_and_offtarget_risk_prediction/cross_run/` only after completed calculations produce comparable records.

## Metric Definitions and Comparison Rules

- Keep PSR, BVP and DNA/insulin polyreactivity panels labeled by exact assay protocol.
