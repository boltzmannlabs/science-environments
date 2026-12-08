# Task 114 — API lifecycle change impact reasoning (site/process change)

Folder identifier: `task-114-api-lifecycle-change-impact`. Domain: **Process chemistry**. Authored 2026-12-08 under the synthetic-chemistry-paper-to-task process (diversified batch); numbering continues sequentially from task-15.

## Scientific problem

API changes (site, route, polymorph, particle size) propagate unpredictably into product specs; impact reasoning is incomplete.

## Main hypothesis

An impact-pathway analysis (change → API attribute shifts → product CQA exposure) for a designated change predicts the same product-impact flags as the supplied change-control record.

## Task objective

1. Characterize the proposed change and attribute shifts
2. Trace impact pathways to product CQAs
3. Rank CQA exposure with evidence
4. Compare against the supplied change-control record (evaluator-only)

## Input specification

- Change description (supplied)
- Product CQA list (supplied)
- Supplied record (evaluator-only)

## Expected outcomes

- Impact pathway map
- Exposure ranking
- Verdict

## Measurable evaluation criteria

1. Every plausible pathway traced
2. Exposure cites attribute shifts
3. Ranks justified
4. Verdict honest

## Tool mapping

Reasoning templates (AVAILABLE); stability/product testing UNAVAILABLE.

Operations that no available tool can enact are explicitly marked UNAVAILABLE in the mapping above and must not be approximated or fabricated by the agent.

## Literature reference data

No experimental results are claimed or fabricated for this specification. Where the benchmark harness designates a reference paper, its quantitative data must be transcribed with source provenance (page/table/scheme) and held evaluator-only before the task is run blind. Until that step is completed, all model outputs are reported as predictions only and no literature-superiority claim is made.

## Known limitations

Reasoning-grade.

## Scoring

See [scoring.md](scoring.md) — four evaluation dimensions (hypothesis generation, workflow planning, workflow execution, outcome), each 0–10; overall = mean.
