# Benchmark: Obligate Bispecific Ternary Complex Kinetics and Hook-Effect Modeling (Emicizumab / IL-6R×IL-8R)

**Task ID:** `task_013_obligate_bispecific_ternary_complex_kinetics_emicizumab`

**Task:** [Obligate Bispecific Ternary Complex Kinetics and Hook-Effect Modeling (Emicizumab / IL-6R×IL-8R)](../../../tasks/task_013_obligate_bispecific_ternary_complex_kinetics_emicizumab/task.md)

## Target and Published Comparison Scope

**Targets:** Factor IXa × Factor X (emicizumab) and IL-6R × IL-8R (mechanistic benchmark). **Format:** Quantitative kinetic / ODE systems model of asymmetric bispecific bridging.

**Published dataset / anchor scope:** Mak, Marszal, Matscheko & Rant (*mAbs* 2023, emicizumab); Ray et al. (*PLoS Comput Biol* 2024, IL-6R×IL-8R ODE benchmark).

## Paper-Reported Computational Results and Reference Anchors

**Primary Sources:** Mak et al., *mAbs* 15:2149053 (2023); Ray et al., *PLoS Comput Biol* (2024); EMD Serono / Northeastern 3-body TCE kinetics (2022–2024).

| Reference / Baseline | Metric / Anchor | Reported Scope / Value |
| --- | --- | --- |
| Emicizumab (Mak et al. 2023) | Obligate cofactor mimic | Moderate micromolar/sub-micromolar FIXa & FX affinities enable rapid turnover without product trapping |
| Ray et al. (PLoS Comput Biol 2024) | ODE benchmark | Quantitative binary vs. ternary receptor-occupancy framework for monospecific vs. bispecific antibodies |

Published reference values remain strictly separate from newly computed measurements. Populate `benchmark/evaluation/task_013_obligate_bispecific_ternary_complex_kinetics_emicizumab/cross_run/` only after completed calculations produce comparable run results.

## Metric Definitions and Comparison Rules

- Document exact ODE solver tolerances, units (M, s^-1), and initial concentrations in `run.json`.
