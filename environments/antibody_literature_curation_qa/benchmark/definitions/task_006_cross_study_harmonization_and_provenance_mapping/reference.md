# Benchmark: Cross-Study Antibody Data Harmonization and Provenance Mapping

**Task ID:** `task_006_cross_study_harmonization_and_provenance_mapping`

**Task:** [Cross-Study Antibody Data Harmonization and Provenance Mapping](../../../tasks/task_006_cross_study_harmonization_and_provenance_mapping/task.md)

## Target and Published Comparison Scope

**Domain context:** Multi-source biomedical dataset deduplication and conflict resolution. **Endpoint:** Accurate conflict-cause attribution and canonical sequence-hash deduplication.

**Published dataset / anchor scope:** Cross-linked SAbDab / Thera-SAbDab / ABDataBench multi-document clusters.

## Paper-Reported Computational Results and Reference Anchors

**Primary Sources:** GAIR-NLP, *ABDataBench* (EMNLP 2026); Raybould et al., *Thera-SAbDab* (*NAR* 2020).

| Reference / Baseline | Metric / Anchor | Reported Scope / Value |
| --- | --- | --- |
| Thera-SAbDab / ABDataBench | Harmonization rule | Sequence-hash identity + assay-condition provenance prevents silent data corruption |

Paper-reported values remain strictly separate from newly computed run outputs. Populate `benchmark/evaluation/task_006_cross_study_harmonization_and_provenance_mapping/cross_run/` only after completed calculations produce comparable records.

## Metric Definitions and Comparison Rules

- Keep every reconciled value linked to its original DOI/patent number and assay protocol.
