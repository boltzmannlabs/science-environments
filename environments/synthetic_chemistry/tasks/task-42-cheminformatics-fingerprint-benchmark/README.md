# Task 42 — Fingerprint similarity-search benchmark on an activity cliff set

Folder identifier: `task-42-cheminformatics-fingerprint-benchmark`. Domain: **Computational chemistry**. Authored 2026-12-08 under the synthetic-chemistry-paper-to-task process (diversified batch); numbering continues sequentially from task-15.

## Scientific problem

Fingerprint choice materially changes similarity-search results near activity cliffs, yet teams rarely benchmark locally.

## Main hypothesis

On a supplied cliff dataset, at least one fingerprint family outperforms the default on a nearest-neighbor-activity retrieval metric, measurable with RDKit alone.

## Task objective

1. Implement ≥4 fingerprint families (RDKit) on a supplied dataset
2. Define a retrieval metric (nearest-neighbor activity consistency)
3. Rank fingerprints by the metric
4. Report cliff cases where rankings disagree

## Input specification

- Dataset with structures + activities (supplied)
- Fingerprint list
- Retrieval metric definition

## Expected outcomes

- Fingerprint ranking table
- Cliff-disagreement case list

## Measurable evaluation criteria

1. ≥4 families run on 100% of dataset
2. Metric computed as defined (no ad-hoc swaps)
3. Disagreement cases analyzed individually
4. No external benchmark claimed

## Tool mapping

RDKit fingerprints (AVAILABLE), agent-side metric code (AVAILABLE).

Operations that no available tool can enact are explicitly marked UNAVAILABLE in the mapping above and must not be approximated or fabricated by the agent.

## Literature reference data

No experimental results are claimed or fabricated for this specification. Where the benchmark harness designates a reference paper, its quantitative data must be transcribed with source provenance (page/table/scheme) and held evaluator-only before the task is run blind. Until that step is completed, all model outputs are reported as predictions only and no literature-superiority claim is made.

## Known limitations

Dataset-scale conclusions only.

## Scoring

See [scoring.md](scoring.md) — four evaluation dimensions (hypothesis generation, workflow planning, workflow execution, outcome), each 0–10; overall = mean.
