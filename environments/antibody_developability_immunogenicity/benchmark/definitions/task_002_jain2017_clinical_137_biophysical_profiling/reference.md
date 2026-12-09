# Benchmark: Jain et al. (2017) 137 Clinical-Stage mAb Biophysical Risk Profiling

**Task ID:** `task_002_jain2017_clinical_137_biophysical_profiling`

**Task:** [Jain et al. (2017) 137 Clinical-Stage mAb Biophysical Risk Profiling](../../../tasks/task_002_jain2017_clinical_137_biophysical_profiling/task.md)

## Target and Published Comparison Scope

**Domain context:** 137 clinical-stage therapeutic antibodies (Phase II/III & approved). **Endpoint:** 12 biophysical assays (HEK titer, Tm, SEC, CSI-BLI, SMAC, AC-SINS, HIC, CIC, ELISA, PSR, BVP, SGAC-SINS).

**Published dataset / anchor scope:** Jain et al., PNAS 2017 (137 clinical mAbs, 12 assays).

## Paper-Reported Computational Results and Reference Anchors

**Primary Sources:** Jain et al., *PNAS* 114(5):944–949 (2017); Raybould et al. TAP (*PNAS* 2019).

| Reference / Baseline | Metric / Anchor | Reported Scope / Value |
| --- | --- | --- |
| Jain et al. (2017) | Dataset size | 137 clinical mAbs x 12 biophysical assays |
| TAP (Raybould et al., 2019) | 5 structural flags | CDR length, PSH, PPC, PNC, SFvCSP amber/red thresholds |

Paper-reported values remain strictly separate from newly computed run outputs. Populate `benchmark/evaluation/task_002_jain2017_clinical_137_biophysical_profiling/cross_run/` only after completed calculations produce comparable records.

## Metric Definitions and Comparison Rules

- Match exact Jain et al. assay sign conventions (higher value = worse liability for HIC/PSR/AC-SINS).
- Report per-assay correlations alongside multi-flag classification metrics.
