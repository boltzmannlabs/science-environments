# Task 100 — Convergent vs linear total-route comparison audit

Folder identifier: `task-100-total-route-convergent-audit`. Domain: **Synthetic methodology**. Authored 2026-12-08 under the synthetic-chemistry-paper-to-task process (diversified batch); numbering continues sequentially from task-15.

## Scientific problem

Total-synthesis route choice (linear vs convergent) drives overall yield and step economy; comparisons are qualitative in reviews.

## Main hypothesis

A step-economy computation (max step count, longest linear sequence, yield sensitivity) for a designated natural product quantifies the convergent-vs-linear advantage consistent with the literature route reports.

## Task objective

1. Extract both routes' step lists from supplied scheme data
2. Compute longest linear sequence and yield-sensitivity metrics
3. Reason practical advantages (late-stage diversification, material risk)
4. Report comparison with provenance

## Input specification

- Two route schemes (supplied)
- Step-economy metric definitions
- Literature route reports (evaluator-only)

## Expected outcomes

- Step-economy table
- Practical-advantage analysis
- Comparison report

## Measurable evaluation criteria

1. Metrics computed from supplied schemes
2. Sensitivity analysis states assumptions
3. Practical analysis cites scheme positions
4. Comparison honest

## Tool mapping

Agent-side calculations (AVAILABLE), literature retrieval (AVAILABLE).

Operations that no available tool can enact are explicitly marked UNAVAILABLE in the mapping above and must not be approximated or fabricated by the agent.

## Literature reference data

No experimental results are claimed or fabricated for this specification. Where the benchmark harness designates a reference paper, its quantitative data must be transcribed with source provenance (page/table/scheme) and held evaluator-only before the task is run blind. Until that step is completed, all model outputs are reported as predictions only and no literature-superiority claim is made.

## Known limitations

Based on supplied schemes only.

## Scoring

See [scoring.md](scoring.md) — four evaluation dimensions (hypothesis generation, workflow planning, workflow execution, outcome), each 0–10; overall = mean.
