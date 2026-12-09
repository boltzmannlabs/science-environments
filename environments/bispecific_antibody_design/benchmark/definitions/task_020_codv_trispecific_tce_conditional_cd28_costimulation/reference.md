# Benchmark: CODV-Ig Trispecific T-Cell Engager (TAA × CD3 × CD28) Quaternary Geometry and Conditional Co-Stimulation

**Task ID:** `task_020_codv_trispecific_tce_conditional_cd28_costimulation`

**Task:** [CODV-Ig Trispecific T-Cell Engager (TAA × CD3 × CD28) Quaternary Geometry and Conditional Co-Stimulation](../../../tasks/task_020_codv_trispecific_tce_conditional_cd28_costimulation/task.md)

## Target and Published Comparison Scope

**Targets:** Tumor-associated antigen (e.g., CD38 / HER2) × CD3ε × CD28. **Format:** Asymmetric CODV-Ig trispecific (1 Fab + 1 CODV dual-variable arm on heterodimeric Fc).

**Published dataset / anchor scope:** Wu et al. (*Nat Cancer* 2020, SAR442257 CD38×CD3×CD28 CODV-Ig) + 2022–2025 trispecific TCE multiscale QSP & geometry studies.

## Paper-Reported Computational Results and Reference Anchors

**Primary Sources:** Wu et al., *Nature Cancer* 1:86 (2020); CODV-Ig trispecific & multiscale QSP studies (2022–2025).

| Reference / Baseline | Metric / Anchor | Reported Scope / Value |
| --- | --- | --- |
| SAR442257 (Wu et al. Nat Cancer 2020) | Clinical CODV-Ig trispecific | CD38×CD3×CD28 CODV-Ig demonstrating potent T-cell activation and sustained antitumor memory |
| Multiscale QSP trispecific models (2022–2025) | Occupancy plateau | Co-engagement shifts narrow bell-shaped bispecific curves toward broader effective occupancy plateaus |

Published reference values remain strictly separate from newly computed measurements. Populate `benchmark/evaluation/task_020_codv_trispecific_tce_conditional_cd28_costimulation/cross_run/` only after completed calculations produce comparable run results.

## Metric Definitions and Comparison Rules

- Report TAA, CD3 and CD28 binding/geometry metrics independently and flag any peripheral target-independent CD28 cross-linking risk.
