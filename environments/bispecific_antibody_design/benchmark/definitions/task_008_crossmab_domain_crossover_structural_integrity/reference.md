# Benchmark: CrossMab (CH1–CL / VH–VL Crossover) Assembly Fidelity and Structural Stability Audit

**Task ID:** `task_008_crossmab_domain_crossover_structural_integrity`

**Task:** [CrossMab (CH1–CL / VH–VL Crossover) Assembly Fidelity and Structural Stability Audit](../../../tasks/task_008_crossmab_domain_crossover_structural_integrity/task.md)

## Target and Published Comparison Scope

**Targets:** Asymmetric IgG-like bispecific Fab domain-crossover arm. **Format:** CrossMab-Fab, CrossMab-CH1-CL, and CrossMab-VH-VL constructs.

**Published dataset / anchor scope:** Roche CrossMab structural & Cryo-EM/SAXS/MD integrative modeling studies (Schaefer et al. *PNAS* 2011; 2020–2025 integrative modeling).

## Paper-Reported Computational Results and Reference Anchors

**Primary Sources:** Schaefer et al., *PNAS* 108:11187 (2011); CrossMab integrative Cryo-EM/SAXS/MD studies (2020–2025).

| Reference / Baseline | Metric / Anchor | Reported Scope / Value |
| --- | --- | --- |
| CrossMab-CH1-CL | Clinical gold standard | Eliminates most HC–LC mispairing with minimal Bence-Jones side products vs. CrossMab-VH-VL |
| CrossMab-VH-VL | Known side-product risk | Can form Bence-Jones-like LC–LC/non-cognate species unless additionally charge-engineered |

Published reference values remain strictly separate from newly computed measurements. Populate `benchmark/evaluation/task_008_crossmab_domain_crossover_structural_integrity/cross_run/` only after completed calculations produce comparable run results.

## Metric Definitions and Comparison Rules

- Report cognate, crossed-mispaired, and Bence-Jones states separately for each CrossMab variant.
