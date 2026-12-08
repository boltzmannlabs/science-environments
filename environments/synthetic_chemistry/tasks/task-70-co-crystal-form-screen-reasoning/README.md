# Task 70 — Co-crystal former + synthon selection reasoning

Folder identifier: `task-70-co-crystal-form-screen-reasoning`. Domain: **Materials chemistry**. Authored 2026-12-08 under the synthetic-chemistry-paper-to-task process (diversified batch); numbering continues sequentially from task-15.

## Scientific problem

Co-crystal design depends on synthon competition (acid–pyridine, amide, OH...) and API functionality; selection is heuristic.

## Main hypothesis

A synthon-competition analysis (pKa difference rule, donor/acceptor inventory) for a designated API ranks supplied formers consistent with literature-reported co-crystals.

## Task objective

1. Inventory the API's synthons (donors/acceptors, pKa classes)
2. Apply synthon-competition rules (pKa gap, complementarity)
3. Rank supplied formers for co-crystal likelihood
4. Compare against literature-reported co-crystals (evaluator-only)

## Input specification

- API SMILES (supplied)
- Former set + pKa data (supplied)
- Synthon rule table
- Literature co-crystals (evaluator-only)

## Expected outcomes

- Synthon inventory
- Competition analysis
- Ranking + verdict

## Measurable evaluation criteria

1. Inventory complete (SMARTS)
2. Rules applied with cited values
3. Ranking total
4. Verdict honest

## Tool mapping

RDKit (AVAILABLE), literature retrieval (AVAILABLE); crystal-structure prediction UNAVAILABLE.

Operations that no available tool can enact are explicitly marked UNAVAILABLE in the mapping above and must not be approximated or fabricated by the agent.

## Literature reference data

No experimental results are claimed or fabricated for this specification. Where the benchmark harness designates a reference paper, its quantitative data must be transcribed with source provenance (page/table/scheme) and held evaluator-only before the task is run blind. Until that step is completed, all model outputs are reported as predictions only and no literature-superiority claim is made.

## Known limitations

No CSP; synthon reasoning only.

## Scoring

See [scoring.md](scoring.md) — four evaluation dimensions (hypothesis generation, workflow planning, workflow execution, outcome), each 0–10; overall = mean.
