# Task 102 — PK/PD reasoning brief for a designated clinical candidate

Folder identifier: `task-102-pk-pd-reasoning-brief`. Domain: **Medicinal chemistry**. Authored 2026-12-08 under the synthetic-chemistry-paper-to-task process (diversified batch); numbering continues sequentially from task-15.

## Scientific problem

PK/PD interpretation of candidate profiles (half-life vs PD duration, exposure–response shape) is done inconsistently across teams.

## Main hypothesis

A structured brief (half-life vs target-coverage window, exposure metric choice, variability flags) for a designated candidate reaches the same go/conditional/no-go reading as the supplied internal assessment.

## Task objective

1. Extract PK parameters and PD markers from supplied data
2. Reason coverage windows and exposure-metric fit
3. Flag variability/translation risks
4. Write the brief; compare against the supplied assessment (evaluator-only)

## Input specification

- PK/PD dataset (supplied)
- Reasoning template
- Supplied assessment (evaluator-only)

## Expected outcomes

- Parameter summary
- Coverage reasoning
- Brief + verdict

## Measurable evaluation criteria

1. Parameters tabulated with units
2. Coverage reasoning cites windows
3. Risks flagged specifically
4. Verdict honest

## Tool mapping

Agent-side analysis (AVAILABLE); PBPK simulation UNAVAILABLE.

Operations that no available tool can enact are explicitly marked UNAVAILABLE in the mapping above and must not be approximated or fabricated by the agent.

## Literature reference data

No experimental results are claimed or fabricated for this specification. Where the benchmark harness designates a reference paper, its quantitative data must be transcribed with source provenance (page/table/scheme) and held evaluator-only before the task is run blind. Until that step is completed, all model outputs are reported as predictions only and no literature-superiority claim is made.

## Known limitations

Reasoning-grade; no modeling.

## Scoring

See [scoring.md](scoring.md) — four evaluation dimensions (hypothesis generation, workflow planning, workflow execution, outcome), each 0–10; overall = mean.
