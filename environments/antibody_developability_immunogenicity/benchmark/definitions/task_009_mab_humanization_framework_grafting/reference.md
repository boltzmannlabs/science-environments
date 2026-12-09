# Benchmark: Antibody Humanization and Framework Grafting with Binding Retention

**Task ID:** `task_009_mab_humanization_framework_grafting`

**Task:** [Antibody Humanization and Framework Grafting with Binding Retention](../../../tasks/task_009_mab_humanization_framework_grafting/task.md)

## Target and Published Comparison Scope

**Domain context:** Preclinical mouse/rabbit-to-human therapeutic mAb conversion. **Endpoint:** OASis humanness identity/percentile, Vernier back-mutation count, structural/interface retention.

**Published dataset / anchor scope:** BioPhi / Hu-mAb clinical humanization benchmark pairs (parent non-human vs. clinical humanized mAb).

## Paper-Reported Computational Results and Reference Anchors

**Primary Sources:** Prihoda et al., *BioPhi* (*mAbs* 2022); Marks et al., *Hu-mAb* (*Bioinformatics* 2021).

| Reference / Baseline | Metric / Anchor | Reported Scope / Value |
| --- | --- | --- |
| BioPhi / Sapiens (2022) | Clinical humanization panel | 25 paired parental-vs-humanized therapeutic mAbs with OASis humanness benchmarks |
| Hu-mAb (2021) | Germline classification | Clinical humanness classification calibrated on Thera-SAbDab |

Paper-reported values remain strictly separate from newly computed run outputs. Populate `benchmark/evaluation/task_009_mab_humanization_framework_grafting/cross_run/` only after completed calculations produce comparable records.

## Metric Definitions and Comparison Rules

- Report humanness, mutation burden, and structural CDR preservation as distinct Pareto axes.
