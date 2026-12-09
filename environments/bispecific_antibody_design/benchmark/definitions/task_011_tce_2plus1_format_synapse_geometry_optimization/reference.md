# Benchmark: 2+1 Bispecific T-Cell Engager (Bivalent TAA × Monovalent CD3) Synapse Geometry

**Task ID:** `task_011_tce_2plus1_format_synapse_geometry_optimization`

**Task:** [2+1 Bispecific T-Cell Engager (Bivalent TAA × Monovalent CD3) Synapse Geometry](../../../tasks/task_011_tce_2plus1_format_synapse_geometry_optimization/task.md)

## Target and Published Comparison Scope

**Targets:** Tumor-associated antigen (e.g., CEA / HER2) × CD3ε. **Format:** Asymmetric 2+1 IgG-like TCE vs. 1+1 IgG-like TCE control.

**Published dataset / anchor scope:** 2+1 CEA/TAA×CD3 CrossMab/IgG-like TCE geometry optimization studies (Bacac et al. *Clin Cancer Res* 2016; 2022–2025 TCE geometry benchmarks).

## Paper-Reported Computational Results and Reference Anchors

**Primary Sources:** Bacac et al. (*Clin Cancer Res* 2016) CEA-TCB 2+1 format; 2022–2025 TCE 2+1 geometry & PBPK studies.

| Reference / Baseline | Metric / Anchor | Reported Scope / Value |
| --- | --- | --- |
| 2+1 head-to-tail (CEA-TCB style) | Clinical 2+1 benchmark | Bivalent TAA avidity + tight head-to-tail CD3 spacing selectively lyses high-CEA tumors |
| 1+1 monovalent baseline | Control format | Lower avidity selectivity threshold on high-vs-low antigen-density cells |

Published reference values remain strictly separate from newly computed measurements. Populate `benchmark/evaluation/task_011_tce_2plus1_format_synapse_geometry_optimization/cross_run/` only after completed calculations produce comparable run results.

## Metric Definitions and Comparison Rules

- Report 1+1 and 2+1 structural geometry and avidity-selectivity metrics in matched rows.
