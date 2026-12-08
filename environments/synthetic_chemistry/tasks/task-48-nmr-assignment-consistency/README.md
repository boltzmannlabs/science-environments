# Task 48 — NMR assignment consistency audit for a supplied structure

Folder identifier: `task-48-nmr-assignment-consistency`. Domain: **Analytical chemistry**. Authored 2026-12-08 under the synthetic-chemistry-paper-to-task process (diversified batch); numbering continues sequentially from task-15.

## Scientific problem

Published NMR assignments sometimes contradict the drawn structure; systematic consistency audits are rare.

## Main hypothesis

A symmetry/shift-reasoning audit of a supplied assignment against its structure flags every inconsistent assignment in a test set.

## Task objective

1. Parse the supplied structure and claimed assignments
2. Check proton/carbon environments against symmetry (RDKit)
3. Reason expected shift ranges per environment (cited tables)
4. Flag inconsistencies with per-atom evidence

## Input specification

- Structure SMILES + claimed assignments (supplied)
- Shift-range reference tables (cited)
- Symmetry-check protocol

## Expected outcomes

- Per-atom consistency table
- Flag list with evidence

## Measurable evaluation criteria

1. 100% of assigned atoms checked
2. Symmetry equivalence computed, not assumed
3. Shift-range comparisons cite tables
4. Flags carry atom-level evidence

## Tool mapping

RDKit symmetry + agent reasoning (AVAILABLE); shift prediction service UNAVAILABLE.

Operations that no available tool can enact are explicitly marked UNAVAILABLE in the mapping above and must not be approximated or fabricated by the agent.

## Literature reference data

No experimental results are claimed or fabricated for this specification. Where the benchmark harness designates a reference paper, its quantitative data must be transcribed with source provenance (page/table/scheme) and held evaluator-only before the task is run blind. Until that step is completed, all model outputs are reported as predictions only and no literature-superiority claim is made.

## Known limitations

Shift ranges are literature tables, not predictions.

## Scoring

See [scoring.md](scoring.md) — four evaluation dimensions (hypothesis generation, workflow planning, workflow execution, outcome), each 0–10; overall = mean.
