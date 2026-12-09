# Benchmark: Evidence-Tier Classification and Scientific Overclaim Detection

**Task ID:** `task_008_evidence_tier_and_overclaim_detection`

**Task:** [Evidence-Tier Classification and Scientific Overclaim Detection](../../../tasks/task_008_evidence_tier_and_overclaim_detection/task.md)

## Target and Published Comparison Scope

**Domain context:** Scientific integrity and automated peer-review auditing. **Endpoint:** Evidence-tier classification F1 and overclaim-detection recall/precision.

**Published dataset / anchor scope:** Curated computational antibody reports + repository evidence-honesty test cases.

## Paper-Reported Computational Results and Reference Anchors

**Primary Sources:** Repository `README.md` & `research/antibody_design/research-notes.md` (three-tier evidence standard); FDA Immunogenicity Guidance.

| Reference / Baseline | Metric / Anchor | Reported Scope / Value |
| --- | --- | --- |
| Repo 3-tier evidence rule | Governance standard | Computational proxy != in vitro measurement != in vivo/clinical proof |

Paper-reported values remain strictly separate from newly computed run outputs. Populate `benchmark/evaluation/task_008_evidence_tier_and_overclaim_detection/cross_run/` only after completed calculations produce comparable records.

## Metric Definitions and Comparison Rules

- Evaluate both false negatives (missed overclaims) and false positives (validly hedged claims wrongly flagged).
