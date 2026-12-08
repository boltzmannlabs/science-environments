# Task 27 — Protecting-group strategy audit for a polyfunctional synthesis

Folder identifier: `task-27-protecting-group-strategy`. Domain: **Synthetic methodology**. Authored 2026-12-08 under the synthetic-chemistry-paper-to-task process (diversified batch); numbering continues sequentially from task-15.

## Scientific problem

Protecting-group choice in polyfunctional intermediates is underdetermined by reactivity alone; systematic audits are rare.

## Main hypothesis

A PG audit (orthogonality matrix + chemoselectivity reasoning) identifies at least one globally better scheme than the naive all-Boc/all-benzyl default.

## Task objective

1. Enumerate reactive functional groups on a designated intermediate
2. Build an orthogonality matrix for candidate PG pairs
3. Propose a minimal PG scheme with deprotection sequence
4. Contrast against the naive default and score both

## Input specification

- Polyfunctional intermediate SMILES (supplied)
- PG orthogonality reference table
- Scoring rubric (steps, risk, atom economy)

## Expected outcomes

- Functional-group inventory
- Orthogonality matrix
- Proposed scheme + contrast scoring

## Measurable evaluation criteria

1. All reactive groups enumerated (RDKit SMARTS check)
2. Matrix covers ≥4 orthogonal PG pairs
3. Scheme minimizes steps or risk vs naive default with stated score
4. No experimental claims

## Tool mapping

RDKit (AVAILABLE), literature retrieval (AVAILABLE); PG-prediction model UNAVAILABLE.

Operations that no available tool can enact are explicitly marked UNAVAILABLE in the mapping above and must not be approximated or fabricated by the agent.

## Literature reference data

No experimental results are claimed or fabricated for this specification. Where the benchmark harness designates a reference paper, its quantitative data must be transcribed with source provenance (page/table/scheme) and held evaluator-only before the task is run blind. Until that step is completed, all model outputs are reported as predictions only and no literature-superiority claim is made.

## Known limitations

No tool scores PG schemes; scoring is rubric-based.

## Scoring

See [scoring.md](scoring.md) — four evaluation dimensions (hypothesis generation, workflow planning, workflow execution, outcome), each 0–10; overall = mean.
