# Benchmark: ABDataBench 22-Field Evidence-Grounded Antibody Record Extraction

**Task ID:** `task_001_abdatabench_paper_22field_record_extraction`

**Task:** [ABDataBench 22-Field Evidence-Grounded Antibody Record Extraction](../../../tasks/task_001_abdatabench_paper_22field_record_extraction/task.md)

## Target and Published Comparison Scope

**Domain context:** Automated biomedical literature curation for AI-ready antibody datasets. **Endpoint:** Entity F1, field-level exact/semantic accuracy, sequence accuracy, and hallucination/over-generation rate.

**Published dataset / anchor scope:** ABDataBench (`GAIR-NLP/ABDataBench`, EMNLP / ACL Anthology 2026).

## Paper-Reported Computational Results and Reference Anchors

**Primary Sources:** GAIR-NLP, *ABDataBench & ABCurator* (*EMNLP / ACL Anthology*, Oct 2026; `github.com/GAIR-NLP/ABDataBench`).

| Reference / Baseline | Metric / Anchor | Reported Scope / Value |
| --- | --- | --- |
| ABDataBench (EMNLP 2026) | Schema & scale | 22-field schema (Core/Standard/Auxiliary); ABCurator multi-agent baseline |
| Known failure mode | Agent bottleneck | High recall paired with over-generation and sequence-to-affinity misattribution |

Paper-reported values remain strictly separate from newly computed run outputs. Populate `benchmark/evaluation/task_001_abdatabench_paper_22field_record_extraction/cross_run/` only after completed calculations produce comparable records.

## Metric Definitions and Comparison Rules

- Pin exact commit hash and document count before grading.
