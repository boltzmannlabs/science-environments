# Task 109 — Elemental impurity (EdIC-style) control reasoning

Folder identifier: `task-109-eed-impurity-control-reasoning`. Domain: **Analytical chemistry**. Authored 2026-12-08 under the synthetic-chemistry-paper-to-task process (diversified batch); numbering continues sequentially from task-15.

## Scientific problem

Elemental impurity control requires per-element source tracing (catalyst, water, equipment, excipients) and risk-based testing; reasoning is inconsistent.

## Main hypothesis

A source-tracing analysis for a designated route (reagents, catalysts, water, contact materials) identifies the dominant elemental-impurity sources matching the supplied supplier/audit data.

## Task objective

1. Trace potential sources per element (cited limits class)
2. Rank sources by contribution plausibility
3. Propose controls (supplier spec, in-process, end-test)
4. Compare against supplied audit data (evaluator-only)

## Input specification

- Route + material list (supplied)
- Elemental reference (cited limits)
- Supplied audit data (evaluator-only)

## Expected outcomes

- Source-tracing table
- Control proposals
- Verdict

## Measurable evaluation criteria

1. Every material traced per relevant element
2. Ranking cites source logic
3. Controls specific per source
4. Verdict honest

## Tool mapping

Literature retrieval (AVAILABLE), reasoning templates (AVAILABLE); ICP execution UNAVAILABLE.

Operations that no available tool can enact are explicitly marked UNAVAILABLE in the mapping above and must not be approximated or fabricated by the agent.

## Literature reference data

No experimental results are claimed or fabricated for this specification. Where the benchmark harness designates a reference paper, its quantitative data must be transcribed with source provenance (page/table/scheme) and held evaluator-only before the task is run blind. Until that step is completed, all model outputs are reported as predictions only and no literature-superiority claim is made.

## Known limitations

Reasoning-grade; limits cited, not measured.

## Scoring

See [scoring.md](scoring.md) — four evaluation dimensions (hypothesis generation, workflow planning, workflow execution, outcome), each 0–10; overall = mean.
