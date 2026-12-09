# Benchmark: SARS-CoV-2 Multi-Variant Breadth Ranking (Wuhan through Omicron/JN.1)

**Task ID:** `task_003_omicron_lineage_breadth_ranking_mab_and_vhh`

**Task:** [SARS-CoV-2 Multi-Variant Breadth Ranking (Wuhan through Omicron/JN.1)](../../../tasks/task_003_omicron_lineage_breadth_ranking_mab_and_vhh/task.md)

## Target and Published Comparison Scope

**Domain context:** Multi-lineage antigenic drift breadth evaluation. **Endpoint:** Per-variant binding retention and overall breadth count (variants retained).

**Published dataset / anchor scope:** CoV-AbDab + published multi-variant neutralization/SPR panels (e.g., Cao et al. / Bloom Lab / LmPro-Nano VHH panels).

## Paper-Reported Computational Results and Reference Anchors

**Primary Sources:** Raybould et al., *CoV-AbDab* (*Bioinformatics* 2021); Cao et al. (*Nature* 2022–2024); LmPro-Nano VHH Omicron studies (2025).

| Reference / Baseline | Metric / Anchor | Reported Scope / Value |
| --- | --- | --- |
| CoV-AbDab / Omicron panels | Breadth challenge | Most ancestral Class 1/2 mAbs lose >1000x potency by XBB.1.5/JN.1; conserved Class 3/4 & VHHs retain breadth |

Paper-reported values remain strictly separate from newly computed run outputs. Populate `benchmark/evaluation/task_003_omicron_lineage_breadth_ranking_mab_and_vhh/cross_run/` only after completed calculations produce comparable records.

## Metric Definitions and Comparison Rules

- Keep binding Kd fold-change and pseudovirus neutralization IC50 fold-change in separate columns.
