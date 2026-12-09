# Benchmark: AI-Guided Common Light Chain (cLC) Design for Manufacturable Bispecifics

**Task ID:** `task_006_common_light_chain_vh_vl_pairing_design`

**Task:** [AI-Guided Common Light Chain (cLC) Design for Manufacturable Bispecifics](../../../tasks/task_006_common_light_chain_vh_vl_pairing_design/task.md)

## Target and Published Comparison Scope

**Targets:** Two distinct therapeutic antigens paired onto one shared VL scaffold. **Format:** Asymmetric IgG-like bispecific with shared common light chain (VH1+VL, VH2+VL).

**Published dataset / anchor scope:** AI-guided common light chain bispecific benchmark (bioRxiv, Oct 2025) + clinical cLC references (e.g., emicizumab).

## Paper-Reported Computational Results and Reference Anchors

**Primary Sources:** *AI-guided design of common light chains to enable manufacturable bispecific antibodies* (bioRxiv, Oct 2025); Sampei et al. (*PLOS ONE* 2013, emicizumab cLC).

| Reference / Baseline | Metric / Anchor | Reported Scope / Value |
| --- | --- | --- |
| AI-guided cLC study (bioRxiv, Oct 2025) | Purity & library reduction | >90% bispecific purity and high titers; 1,000x smaller experimental screening library |
| Parental Fab controls | Baseline VH1–VL1 and VH2–VL2 | Reference interface energy, ipTM and antigen binding anchors |

Published reference values remain strictly separate from newly computed measurements. Populate `benchmark/evaluation/task_006_common_light_chain_vh_vl_pairing_design/cross_run/` only after completed calculations produce comparable run results.

## Metric Definitions and Comparison Rules

- Evaluate VH1–cLC and VH2–cLC complexes independently; never average a strong arm with a broken arm.
- Report folding stability (ddG_fold) and humanness (OASis) alongside pairing metrics.
