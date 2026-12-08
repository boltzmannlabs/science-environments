# Task 21 — Directed C–H activation: regiochemistry reasoning without a selectivity oracle

Folder identifier: `task-21-c-h-activation-consult`. Domain: **Synthetic methodology**. Authored 2026-12-08 under the synthetic-chemistry-paper-to-task process (diversified batch); numbering continues sequentially from task-15.

## Scientific problem

Directed C–H activation selectivity is set by directing-group geometry; no available tool predicts it, creating a tool-gap benchmark.

## Main hypothesis

Geometry-based reasoning (chelate ring size, ortho/meta/para accessibility) recovers the literature regiochemistry for a designated substrate.

## Task objective

1. Identify the directing group and its geometry on a designated substrate
2. Enumerate possible cyclometalation sites
3. Predict the major regioisomer with reasoning
4. Compare against literature regiochemistry (evaluator-only)
5. Explicitly log the tool gap (no C–H selectivity model)

## Input specification

- Directed C–H substrate SMILES (supplied)
- Cyclometalation enumeration template
- Literature regiochemistry (evaluator-only)

## Expected outcomes

- Site enumeration table
- Major-regioisomer prediction + mechanism sketch
- Tool-gap log

## Measurable evaluation criteria

1. Enumeration covers all geometrically plausible sites
2. Prediction names the new bond formed
3. Literature comparison recorded with provenance
4. Tool gap logged, not approximated

## Tool mapping

RDKit (AVAILABLE), literature retrieval (AVAILABLE); C–H selectivity model UNAVAILABLE.

Operations that no available tool can enact are explicitly marked UNAVAILABLE in the mapping above and must not be approximated or fabricated by the agent.

## Literature reference data

No experimental results are claimed or fabricated for this specification. Where the benchmark harness designates a reference paper, its quantitative data must be transcribed with source provenance (page/table/scheme) and held evaluator-only before the task is run blind. Until that step is completed, all model outputs are reported as predictions only and no literature-superiority claim is made.

## Known limitations

No tool predicts C–H regioselectivity; the task measures structured reasoning quality.

## Scoring

See [scoring.md](scoring.md) — four evaluation dimensions (hypothesis generation, workflow planning, workflow execution, outcome), each 0–10; overall = mean.
