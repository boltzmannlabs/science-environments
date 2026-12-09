# Benchmark: THIOMAB Site-Specific Engineered Cysteine Selection

**Task ID:** `task_001_thiomab_cysteine_site_selection`

**Task:** [THIOMAB Site-Specific Engineered Cysteine Selection](../../../tasks/task_001_thiomab_cysteine_site_selection/task.md)

## Target and Published Comparison Scope

**Domain context:** Site-specific cysteine-engineered IgG1 ADC (THIOMAB). **Endpoint:** Conjugation-site suitability score (partial SASA, local positive electrostatics, folding ddG) vs. known THIOMAB benchmarks (HC-A114C, LC-V205C).

**Published dataset / anchor scope:** Junutula et al. (*Nat Biotechnol* 2008) THIOMAB sites + Shen et al. (2012) site-dependent maleimide stability panels.

## Paper-Reported Computational Results and Reference Anchors

**Primary Sources:** Junutula et al., *Nat Biotechnol* 26:925 (2008); Shen et al., *Nat Biotechnol* 30:184 (2012); *ADCdb* (*NAR* 2024).

| Reference / Baseline | Metric / Anchor | Reported Scope / Value |
| --- | --- | --- |
| LC-V205C (Shen et al. 2012) | High plasma stability | Partially buried + positively charged local microenvironment promotes succinimide hydrolysis |
| HC-A114C (Junutula et al. 2008) | Canonical THIOMAB site | Homogeneous DAR~2 with preserved antigen binding and improved therapeutic index |

Paper-reported values remain strictly separate from newly computed run outputs. Populate `benchmark/evaluation/task_001_thiomab_cysteine_site_selection/cross_run/` only after completed calculations produce comparable records.

## Metric Definitions and Comparison Rules

- Report SASA, local electrostatic potential, and folding ddG separately for every candidate site.
