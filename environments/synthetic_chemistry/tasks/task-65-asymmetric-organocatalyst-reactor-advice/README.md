# Task 65 — Reactive-distillation coupling advice for an asymmetric liquid product

Folder identifier: `task-65-asymmetric-organocatalyst-reactor-advice`. Domain: **Catalysis**. Authored 2026-12-08 under the synthetic-chemistry-paper-to-task process (diversified batch); numbering continues sequentially from task-15.

## Scientific problem

Equilibrium-limited asymmetric steps benefit from byproduct removal, but reactor-coupling advice conflates batch/flow and enactment limits.

## Main hypothesis

Equilibrium reasoning (byproduct identity, volatility, thermal stability) produces actionable reactor-coupling advice for a designated step, clearly labeled unenacted.

## Task objective

1. Identify the equilibrium-limiting byproduct for a designated step
2. Assess removal options (distillation, azeotrope, scavenger) with reasoning
3. Recommend a coupling strategy with constraints
4. State enactment limits explicitly

## Input specification

- Reaction SMILES (supplied)
- Byproduct property reference
- Coupling-template

## Expected outcomes

- Byproduct analysis
- Removal-option table
- Recommendation + limits memo

## Measurable evaluation criteria

1. Byproduct identified and characterized (cited properties)
2. ≥3 removal options reasoned
3. Recommendation states temperature/vacuum constraints
4. Enactment limits explicit; no fabricated run data

## Tool mapping

Literature retrieval (AVAILABLE), RDKit (AVAILABLE); process simulation UNAVAILABLE.

Operations that no available tool can enact are explicitly marked UNAVAILABLE in the mapping above and must not be approximated or fabricated by the agent.

## Literature reference data

No experimental results are claimed or fabricated for this specification. Where the benchmark harness designates a reference paper, its quantitative data must be transcribed with source provenance (page/table/scheme) and held evaluator-only before the task is run blind. Until that step is completed, all model outputs are reported as predictions only and no literature-superiority claim is made.

## Known limitations

No reactor simulation; advice is design-grade.

## Scoring

See [scoring.md](scoring.md) — four evaluation dimensions (hypothesis generation, workflow planning, workflow execution, outcome), each 0–10; overall = mean.
