# Benchmark: Non-Specific Clearance and Pharmacokinetic (PK) Liability Flagging

**Task ID:** `task_011_nonspecific_clearance_and_pk_flagging`

**Task:** [Non-Specific Clearance and Pharmacokinetic (PK) Liability Flagging](../../../tasks/task_011_nonspecific_clearance_and_pk_flagging/task.md)

## Target and Published Comparison Scope

**Domain context:** Linear/non-specific clearance risk independent of TMDD. **Endpoint:** Systemic clearance CL (mL/day/kg) and fast-clearance flag (>8–10 mL/day/kg).

**Published dataset / anchor scope:** FLAb2 PK / clearance datasets (e.g., Grinshpun / Avery / Sharma clinical PK panels).

## Paper-Reported Computational Results and Reference Anchors

**Primary Sources:** FLAb2 PK subset (bioRxiv, Dec 2025); Sharma et al. (*PNAS* 2014); Avery et al. (*mAbs* 2018).

| Reference / Baseline | Metric / Anchor | Reported Scope / Value |
| --- | --- | --- |
| Sharma et al. (2014) | Fv charge/hydrophobicity rule | Extreme Fv net charge (pH 5.5) and high CDR hydrophobicity correlate with fast NHP clearance |
| FLAb2 PK subset (2025) | Multi-model evaluation | PK remains data-scarce; physics/charge descriptors rival large PLMs |

Paper-reported values remain strictly separate from newly computed run outputs. Populate `benchmark/evaluation/task_011_nonspecific_clearance_and_pk_flagging/cross_run/` only after completed calculations produce comparable records.

## Metric Definitions and Comparison Rules

- Exclude or explicitly stratify target-mediated drug disposition (TMDD) measurements.
