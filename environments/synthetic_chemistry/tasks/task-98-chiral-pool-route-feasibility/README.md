# Task 98 — Chiral-pool starting-material route feasibility analysis

Folder identifier: `task-98-chiral-pool-route-feasibility`. Domain: **Synthetic methodology**. Authored 2026-12-08 under the synthetic-chemistry-paper-to-task process (diversified batch); numbering continues sequentially from task-15.

## Scientific problem

Chiral-pool routes can be cheaper and enantiopure but fail when stereocenter mapping is forced; feasibility analysis is rare.

## Main hypothesis

A stereocenter-mapping analysis (target centers vs pool-derived centers, inversion risk) identifies which designated targets are chiral-pool-feasible.

## Task objective

1. Enumerate target stereocenters and their configurations
2. Map pool-derived stereocenters (sugars, amino acids, terpenes) onto the target
3. Flag forced inversions/racemization risks
4. Report feasibility per target with evidence

## Input specification

- Target SMILES + stereocenters (supplied)
- Chiral-pool reference set (supplied)
- Mapping template

## Expected outcomes

- Stereocenter map
- Risk flags
- Feasibility report

## Measurable evaluation criteria

1. Every target stereocenter mapped or flagged unmapped
2. Risk flags cite mapping conflicts
3. Feasibility per target explicit
4. No stereochemical claims without mapping

## Tool mapping

RDKit stereochemistry checks (AVAILABLE), literature retrieval (AVAILABLE).

Operations that no available tool can enact are explicitly marked UNAVAILABLE in the mapping above and must not be approximated or fabricated by the agent.

## Literature reference data

No experimental results are claimed or fabricated for this specification. Where the benchmark harness designates a reference paper, its quantitative data must be transcribed with source provenance (page/table/scheme) and held evaluator-only before the task is run blind. Until that step is completed, all model outputs are reported as predictions only and no literature-superiority claim is made.

## Known limitations

Mapping reasoning; no asymmetric synthesis enactment.

## Scoring

See [scoring.md](scoring.md) — four evaluation dimensions (hypothesis generation, workflow planning, workflow execution, outcome), each 0–10; overall = mean.
