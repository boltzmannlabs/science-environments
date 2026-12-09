# Benchmark: DVD-Ig, CODV-Ig and IgG-scFv Linker Length and Inner-Domain Steric Accessibility

**Task ID:** `task_009_dvd_ig_and_igg_scfv_inner_domain_steric_hindrance`

**Task:** [DVD-Ig, CODV-Ig and IgG-scFv Linker Length and Inner-Domain Steric Accessibility](../../../tasks/task_009_dvd_ig_and_igg_scfv_inner_domain_steric_hindrance/task.md)

## Target and Published Comparison Scope

**Targets:** Dual-target symmetric tetravalent bispecific (Outer Fv + Inner Fv). **Format:** DVD-Ig, CODV-Ig, and IgG-scFv (N- or C-terminal appended).

**Published dataset / anchor scope:** 2020–2025 computational MD/SAXS/docking studies on DVD-Ig, CODV-Ig, and IgG-scFv steric hindrance & linker geometry.

## Paper-Reported Computational Results and Reference Anchors

**Primary Sources:** Wu et al. (*Nat Biotechnol* 2007) DVD-Ig; Steinmetz et al. (*mAbs* 2016) CODV-Ig; 2020–2025 MD/SAXS linker-geometry studies.

| Reference / Baseline | Metric / Anchor | Reported Scope / Value |
| --- | --- | --- |
| Short-linker DVD-Ig | Classic failure mode | Outer Fv sterically blocks large-antigen access to inner Fv, dropping inner affinity 10–100x |
| Long-linker / CODV-Ig | Steric relief benchmark | Longer linkers or crossover CODV geometry restore inner-domain accessibility |

Published reference values remain strictly separate from newly computed measurements. Populate `benchmark/evaluation/task_009_dvd_ig_and_igg_scfv_inner_domain_steric_hindrance/cross_run/` only after completed calculations produce comparable run results.

## Metric Definitions and Comparison Rules

- Always report inner-domain and outer-domain binding accessibility separately for every orientation and linker length.
