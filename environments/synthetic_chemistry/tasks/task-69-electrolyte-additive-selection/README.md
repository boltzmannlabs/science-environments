# Task 69 — Electrolyte additive selection for a high-voltage cell chemistry

Folder identifier: `task-69-electrolyte-additive-selection`. Domain: **Materials chemistry**. Authored 2026-12-08 under the synthetic-chemistry-paper-to-task process (diversified batch); numbering continues sequentially from task-15.

## Scientific problem

Electrolyte additive packages target specific failure modes (CEI growth, gas, flame); selection reasoning is proprietary and scattered.

## Main hypothesis

A failure-mode-first analysis for a designated high-voltage chemistry ranks a supplied additive set consistent with literature-reported cell performance trends.

## Task objective

1. Characterize the cell chemistry's failure modes
2. Profile a supplied additive set (oxidation window, film-forming class, gas risk)
3. Match additives to failure modes with reasoning
4. Rank an additive package and compare against literature trends (evaluator-only)

## Input specification

- Cell chemistry (supplied)
- Additive set + windows (supplied)
- Failure-mode reference
- Literature trends (evaluator-only)

## Expected outcomes

- Failure-mode analysis
- Additive matching
- Package ranking + verdict

## Measurable evaluation criteria

1. Failure modes cited per chemistry
2. Windows compared with cited values
3. Package composition reasoned (synergy/antagonism)
4. Verdict honest; no cycle-life fabrication

## Tool mapping

Literature retrieval (AVAILABLE); electrochemistry simulation UNAVAILABLE.

Operations that no available tool can enact are explicitly marked UNAVAILABLE in the mapping above and must not be approximated or fabricated by the agent.

## Literature reference data

No experimental results are claimed or fabricated for this specification. Where the benchmark harness designates a reference paper, its quantitative data must be transcribed with source provenance (page/table/scheme) and held evaluator-only before the task is run blind. Until that step is completed, all model outputs are reported as predictions only and no literature-superiority claim is made.

## Known limitations

Reasoning-grade; no cell modeling.

## Scoring

See [scoring.md](scoring.md) — four evaluation dimensions (hypothesis generation, workflow planning, workflow execution, outcome), each 0–10; overall = mean.
