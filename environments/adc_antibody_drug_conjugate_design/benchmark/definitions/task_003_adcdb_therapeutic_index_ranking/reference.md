# Benchmark: ADCdb Multi-Component Potency and Therapeutic-Index Ranking

**Task ID:** `task_003_adcdb_therapeutic_index_ranking`

**Task:** [ADCdb Multi-Component Potency and Therapeutic-Index Ranking](../../../tasks/task_003_adcdb_therapeutic_index_ranking/task.md)

## Target and Published Comparison Scope

**Domain context:** Data-driven ADC activity and selectivity modeling. **Endpoint:** Signed Spearman rho and AUROC for potent/selective ADCs on held-out target/scaffold splits.

**Published dataset / anchor scope:** ADCdb (Shen et al. / Feng Zhu Lab, *Nucleic Acids Research* 52(D1), 2024).

## Paper-Reported Computational Results and Reference Anchors

**Primary Sources:** Shen et al. / Zhu Lab, *ADCdb: the database of antibody-drug conjugates*, *Nucleic Acids Research* 52(D1) (2024).

| Reference / Baseline | Metric / Anchor | Reported Scope / Value |
| --- | --- | --- |
| ADCdb (NAR 2024) | Database scope | Thousands of approved, clinical and preclinical ADC entries with antibody, linker, payload, DAR and bioactivity |

Paper-reported values remain strictly separate from newly computed run outputs. Populate `benchmark/evaluation/task_003_adcdb_therapeutic_index_ranking/cross_run/` only after completed calculations produce comparable records.

## Metric Definitions and Comparison Rules

- Pin exact ADCdb release date and report exact filtered row counts.
