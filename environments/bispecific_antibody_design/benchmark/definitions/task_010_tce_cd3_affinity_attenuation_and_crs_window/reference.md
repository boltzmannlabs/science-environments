# Benchmark: T-Cell Engager (TCE) Anti-CD3 Arm Affinity Attenuation for CRS Mitigation

**Task ID:** `task_010_tce_cd3_affinity_attenuation_and_crs_window`

**Task:** [T-Cell Engager (TCE) Anti-CD3 Arm Affinity Attenuation for CRS Mitigation](../../../tasks/task_010_tce_cd3_affinity_attenuation_and_crs_window/task.md)

## Target and Published Comparison Scope

**Targets:** Human/cynomolgus CD3ε (T-cell receptor complex) paired with a tumor-associated antigen arm. **Format:** Anti-CD3 Fab or scFv arm in an Fc-silenced bispecific TCE.

**Published dataset / anchor scope:** Systematic CD3 affinity-attenuation panels (*Expert Opin Drug Discov* 2025; clinical BCMA×CD3 and HER2×CD3 TCE programs).

## Paper-Reported Computational Results and Reference Anchors

**Primary Sources:** CD3 affinity-attenuation review (*Expert Opin Drug Discov* 2025); Trinklein et al. (*mAbs* 2019) attenuated-CD3 TCEs; clinical BCMA×CD3/HER2×CD3 studies.

| Reference / Baseline | Metric / Anchor | Reported Scope / Value |
| --- | --- | --- |
| High-affinity CD3 WT (~1–5 nM) | CRS-prone baseline | Triggers high systemic IL-6/TNF-α cytokine spikes and peripheral T-cell sink |
| Attenuated CD3 (~30–200 nM) | Optimal TCE window | Maintains potent tumor killing while drastically reducing cytokine release |

Published reference values remain strictly separate from newly computed measurements. Populate `benchmark/evaluation/task_010_tce_cd3_affinity_attenuation_and_crs_window/cross_run/` only after completed calculations produce comparable run results.

## Metric Definitions and Comparison Rules

- Computational CD3 ddG attenuation does not prove clinical CRS safety; label outputs strictly as computational proxies.
