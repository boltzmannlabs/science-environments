# Task 37 — Tautomer and protomer distribution audit for a heteroaromatic API

Folder identifier: `task-37-tautomer-site-audit`. Domain: **Computational chemistry**. Authored 2026-12-08 under the synthetic-chemistry-paper-to-task process (diversified batch); numbering continues sequentially from task-15.

## Scientific problem

Tautomer/protomer choice changes pKa, docking pose, and X-ray comparison; hand-waving is common.

## Main hypothesis

Enumerated tautomer/protomer set with RDKit-computed descriptors plus cited pKa reasoning identifies the dominant form under physiological pH better than the drawn form alone.

## Task objective

1. Enumerate all reasonable tautomers/protomers of a designated heteroaromatic
2. Compute descriptor deltas per tautomer
3. Apply pH-based dominance reasoning (cited pKa ranges)
4. Report the dominant form vs the drawn form with uncertainty

## Input specification

- API SMILES (supplied)
- Tautomer enumeration protocol
- pKa reference ranges (cited sources)

## Expected outcomes

- Tautomer/protomer table
- Dominance analysis
- Drawn-vs-dominant verdict

## Measurable evaluation criteria

1. Enumeration covers all chemically reasonable states (documented)
2. Each state parsed in RDKit
3. Dominance argument cites pKa ranges with sources
4. Verdict includes uncertainty statement

## Tool mapping

RDKit (AVAILABLE), literature retrieval (AVAILABLE); dedicated pKa predictor UNAVAILABLE here.

Operations that no available tool can enact are explicitly marked UNAVAILABLE in the mapping above and must not be approximated or fabricated by the agent.

## Literature reference data

No experimental results are claimed or fabricated for this specification. Where the benchmark harness designates a reference paper, its quantitative data must be transcribed with source provenance (page/table/scheme) and held evaluator-only before the task is run blind. Until that step is completed, all model outputs are reported as predictions only and no literature-superiority claim is made.

## Known limitations

No rigorous pKa computation; dominance is reasoned from cited ranges.

## Scoring

See [scoring.md](scoring.md) — four evaluation dimensions (hypothesis generation, workflow planning, workflow execution, outcome), each 0–10; overall = mean.
