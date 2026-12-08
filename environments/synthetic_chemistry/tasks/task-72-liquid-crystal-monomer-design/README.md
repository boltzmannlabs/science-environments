# Task 72 — Liquid-crystal monomer design reasoning for a display application

Folder identifier: `task-72-liquid-crystal-monomer-design`. Domain: **Materials chemistry**. Authored 2026-12-08 under the synthetic-chemistry-paper-to-task process (diversified batch); numbering continues sequentially from task-15.

## Scientific problem

LC monomer design couples mesophase range, birefringence, and polymerization rate; reasoning is scattered.

## Main hypothesis

A structural-fragment analysis (core rigidity, terminal chains, lateral substituents) over a supplied monomer set ranks candidates consistent with literature mesophase ranges.

## Task objective

1. Profile a supplied monomer set (cores, chains, lateral groups)
2. Reason mesophase-type and range trends
3. Reason polymerization compatibility
4. Rank for the display application and compare against literature (evaluator-only)

## Input specification

- Monomer set (supplied)
- Application targets (supplied)
- Fragment-trend reference
- Literature data (evaluator-only)

## Expected outcomes

- Monomer profiles
- Trend reasoning
- Ranking + verdict

## Measurable evaluation criteria

1. All monomers parsed + profiled
2. Trend reasoning cites fragment effects
3. Polymerization compatibility reasoned
4. Verdict honest

## Tool mapping

RDKit (AVAILABLE), literature retrieval (AVAILABLE); LC simulation UNAVAILABLE.

Operations that no available tool can enact are explicitly marked UNAVAILABLE in the mapping above and must not be approximated or fabricated by the agent.

## Literature reference data

No experimental results are claimed or fabricated for this specification. Where the benchmark harness designates a reference paper, its quantitative data must be transcribed with source provenance (page/table/scheme) and held evaluator-only before the task is run blind. Until that step is completed, all model outputs are reported as predictions only and no literature-superiority claim is made.

## Known limitations

Reasoning-grade trends.

## Scoring

See [scoring.md](scoring.md) — four evaluation dimensions (hypothesis generation, workflow planning, workflow execution, outcome), each 0–10; overall = mean.
