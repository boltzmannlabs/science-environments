# Benchmark: EGFR / Cetuximab: Antibody Interface Mutation-Effect Scoring

**Task ID:** `task_023_abagym_antibody_interface_mutation_scoring`

**Task:** [EGFR / Cetuximab: Antibody Interface Mutation-Effect Scoring](../../../tasks/monoclonal_antibody_design/task_023_abagym_antibody_interface_mutation_scoring.md)

**Document role:** Published computational reference; calculated task results belong in a future `comparison.md`.

## Target and Published Comparison Scope

**Task case:** Human EGFR–cetuximab, source experiment `EGFR_2013_Cetuximab`.

**Published population:** Interface-mutation DMS experiments across AbAgym. The averages below include multiple targets and mutation partners; they are not EGFR-only scores.

## Paper-Reported Computational Results

**Source:** [AbAgym, mAbs 2025, Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC12645894/#t0001), “Benchmarking of predictors”; additional endpoints in Supplementary Section 5.

| Published method | Mean per-DMS Spearman ρ ↑ | Mean per-DMS ROC-AUC ↑ |
| --- | --- | --- |
| FoldX5.1 | 0.25 | 0.72 |
| BeAtMuSiC | 0.20 | 0.63 |
| korpm | -0.04 | 0.48 |
| CI | 0.01 | 0.56 |
| LOR | -0.05 | 0.52 |
| SAAMBE-3D | 0.11 | 0.58 |
| mCSM-AB | 0.01 | 0.49 |
| SaProt | 0.01 | 0.54 |
| RSA baseline | 0.28 | 0.69 |

Values retain Table 1's method names, signs and precision. CI denotes conservation index; LOR denotes log-odds ratio; RSA denotes relative solvent accessibility.

## Metric Definitions and Comparison Rules

- Compute Spearman correlation and ROC-AUC separately within each source DMS experiment.
- ROC-AUC labels the top 5% most disruptive interface mutations in each DMS as positive.
- Match the source interface definition, mutation population, score direction and threshold ties.
- Report a new cetuximab-only result separately from these cross-DMS averages.
