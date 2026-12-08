# Task 112 — Green-chemistry metric audit for two competing routes

Folder identifier: `task-112-green-metrics-audit`. Domain: **Process chemistry**. Authored 2026-12-08 under the synthetic-chemistry-paper-to-task process (diversified batch); numbering continues sequentially from task-15.

## Scientific problem

Green claims rest on metric choice; audits comparing routes across E-factor/PMI/hazard axes are rare and usually single-metric.

## Main hypothesis

A multi-metric audit (mass intensity, solvent share, hazard class scores) for two designated routes produces a recommendation that survives all three axes or exposes the trade-off explicitly.

## Task objective

1. Compute mass metrics from supplied route data
2. Score hazard classes per route (cited rules)
3. Compare across axes; identify trade-offs
4. Recommend with explicit caveat structure

## Input specification

- Two route datasets (supplied)
- Metric definitions
- Hazard rule set (cited)

## Expected outcomes

- Metric table
- Trade-off analysis
- Recommendation

## Measurable evaluation criteria

1. All metrics computed from supplied data
2. Hazard scores rule-cited
3. Trade-offs explicit (no single-metric victory claimed unless true)
4. Recommendation caveated

## Tool mapping

Agent-side calculations (AVAILABLE), literature retrieval (AVAILABLE).

Operations that no available tool can enact are explicitly marked UNAVAILABLE in the mapping above and must not be approximated or fabricated by the agent.

## Literature reference data

No experimental results are claimed or fabricated for this specification. Where the benchmark harness designates a reference paper, its quantitative data must be transcribed with source provenance (page/table/scheme) and held evaluator-only before the task is run blind. Until that step is completed, all model outputs are reported as predictions only and no literature-superiority claim is made.

## Known limitations

Based on supplied data only.

## Scoring

See [scoring.md](scoring.md) — four evaluation dimensions (hypothesis generation, workflow planning, workflow execution, outcome), each 0–10; overall = mean.
