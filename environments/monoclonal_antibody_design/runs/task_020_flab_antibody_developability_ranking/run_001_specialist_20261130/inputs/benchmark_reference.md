# Benchmark: VEGF / G6.31: Antibody Expression Ranking

**Task ID:** `task_020_flab_antibody_developability_ranking`

**Task:** [VEGF / G6.31: Antibody Expression Ranking](../../../tasks/monoclonal_antibody_design/task_020_flab_antibody_developability_ranking.md)

**Document role:** Published computational reference; calculated task results belong in a future `comparison.md`.

## Target and Published Comparison Scope

**Antigen context:** Human VEGF. **Reference antibody:** G6.31. **Endpoint:** Expression enrichment.

**Published population:** `Koenig G6 Exp.`, the 4,275-variant anti-VEGF expression dataset.

## Paper-Reported Computational Results

**Source:** [FLAb workshop paper and supplement](https://www.mlsb.io/papers_2023/FLAb_Benchmarking_deep_learning_methods_for_antibody_fitness_prediction.pdf), Supplementary Tables **2, 4 and 6**, `Koenig G6 Exp.` row; PDF pages 19, 21 and 23.

| Model | Pearson r | Spearman ρ | Kendall τ |
| --- | --- | --- | --- |
| AntiBERTy | 0.27 | 0.24 | 0.16 |
| IgLM | 0.27 | 0.21 | 0.14 |
| ProtGPT2 | 0.23 | 0.18 | 0.15 |
| ProGen2 Small | 0.56 | 0.45 | 0.31 |
| ProGen2 Medium | 0.56 | 0.40 | 0.28 |
| ProGen2 OAS | 0.20 | 0.18 | 0.12 |
| ProGen2 Base | 0.53 | 0.39 | 0.27 |
| ProGen2 Large | 0.49 | 0.38 | 0.25 |
| ProGen2 BFD90 | 0.51 | 0.38 | 0.26 |
| ProGen2 Xlarge | 0.50 | 0.33 | 0.22 |
| ProteinMPNN | -0.03 | -0.03 | -0.04 |
| ESM-IF | 0.03 | 0.01 | -0.03 |
| Rosetta | 0.03 | 0.02 | 0.00 |

Values preserve the tables' signs and two-decimal precision.

## Metric Definitions and Comparison Rules

- Pearson, Spearman and Kendall quantify linear, rank and ordinal agreement, respectively.
- Match the source paired-chain scoring, expression labels and correlation convention.
- Preserve table signs; Figure 2 separately inverts expression correlations for visualization.
- Compare this expression dataset independently of other FLAb properties or antibody families.
