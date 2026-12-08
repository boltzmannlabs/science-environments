# Task 96 — Fluorinated building-block map for an MCI-style campaign

Folder identifier: `task-96-fluorinated-building-block-map`. Domain: **Synthetic methodology**. Authored 2026-12-08 under the synthetic-chemistry-paper-to-task process (diversified batch); numbering continues sequentially from task-15.

## Scientific problem

Fluorine-scoped campaigns need building-block inventories with electronic rationale; ad-hoc lists miss key positions.

## Main hypothesis

A position-by-position F/H-swap map for a designated scaffold enumerates blocks whose electronic effects match the SAR hypothesis, validated structurally.

## Task objective

1. Enumerate symmetry-unique positions on the scaffold
2. Propose F-containing blocks per position with electronic rationale
3. Check block availability class (catalog/literature/custom)
4. Report the map with per-position confidence

## Input specification

- Scaffold SMILES (supplied)
- Position-enumeration protocol
- Block reference (supplied)
- SAR hypothesis (supplied)

## Expected outcomes

- Position map
- Block table with rationale
- Confidence report

## Measurable evaluation criteria

1. All positions enumerated (RDKit symmetry check)
2. Every block parses + attaches at the stated position
3. Rationale cites electronic effect
4. Confidence tied to availability class

## Tool mapping

RDKit (AVAILABLE), literature retrieval (AVAILABLE); catalog API UNAVAILABLE (availability class only).

Operations that no available tool can enact are explicitly marked UNAVAILABLE in the mapping above and must not be approximated or fabricated by the agent.

## Literature reference data

No experimental results are claimed or fabricated for this specification. Where the benchmark harness designates a reference paper, its quantitative data must be transcribed with source provenance (page/table/scheme) and held evaluator-only before the task is run blind. Until that step is completed, all model outputs are reported as predictions only and no literature-superiority claim is made.

## Known limitations

Availability is class-level, not live catalog.

## Scoring

See [scoring.md](scoring.md) — four evaluation dimensions (hypothesis generation, workflow planning, workflow execution, outcome), each 0–10; overall = mean.
