# Task 68 — Perovskite passivation-additive reasoning

Folder identifier: `task-68-perovskite-additive-reasoning`. Domain: **Materials chemistry**. Authored 2026-12-08 under the synthetic-chemistry-paper-to-task process (diversified batch); numbering continues sequentially from task-15.

## Scientific problem

Perovskite passivation additives are chosen by trial; structure-property reasoning (Lewis base/acid, size, volatility) is underdocumented.

## Main hypothesis

A defect-targeted additive analysis (undercoordinated Pb2+, halide vacancies, A-site vacancies) for a designated composition ranks additives consistent with literature-reported device trends.

## Task objective

1. Identify dominant defects for the designated composition
2. Classify supplied additives (Lewis base/acid, size, volatility class)
3. Match additives to defects with reasoning
4. Rank and compare against literature device trends (evaluator-only)

## Input specification

- Perovskite composition (supplied)
- Additive set + properties (supplied)
- Defect reference
- Literature trends (evaluator-only)

## Expected outcomes

- Defect analysis
- Additive matching table
- Ranking + verdict

## Measurable evaluation criteria

1. Defects tied to composition chemistry
2. Every additive classified with cited properties
3. Matching names the defect addressed per additive
4. No efficiency numbers fabricated

## Tool mapping

Literature retrieval (AVAILABLE), RDKit for organic additives (AVAILABLE); device simulation UNAVAILABLE.

Operations that no available tool can enact are explicitly marked UNAVAILABLE in the mapping above and must not be approximated or fabricated by the agent.

## Literature reference data

No experimental results are claimed or fabricated for this specification. Where the benchmark harness designates a reference paper, its quantitative data must be transcribed with source provenance (page/table/scheme) and held evaluator-only before the task is run blind. Until that step is completed, all model outputs are reported as predictions only and no literature-superiority claim is made.

## Known limitations

Reasoning-grade; no device physics.

## Scoring

See [scoring.md](scoring.md) — four evaluation dimensions (hypothesis generation, workflow planning, workflow execution, outcome), each 0–10; overall = mean.
