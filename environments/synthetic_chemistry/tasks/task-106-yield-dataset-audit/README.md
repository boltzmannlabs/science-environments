# Task 106 — Reaction-yield dataset audit for ML-readiness

Folder identifier: `task-106-yield-dataset-audit`. Domain: **Computational chemistry**. Authored 2026-12-08 under the synthetic-chemistry-paper-to-task process (diversified batch); numbering continues sequentially from task-15.

## Scientific problem

Yield datasets used for ML carry systematic issues (censoring, duplicate reactions, missing references, scale mixing) that inflate apparent model quality.

## Main hypothesis

A structured audit (duplicate detection, censoring flags, reference completeness, scale-mixing flags) on a supplied yield dataset surfaces the same defect classes as expert review.

## Task objective

1. Detect duplicate/near-duplicate reactions (canonical + conditions)
2. Flag censored and scale-mixed yields
3. Check reference completeness
4. Report dataset-health scorecard vs expert review (evaluator-only)

## Input specification

- Yield dataset (supplied)
- Audit protocol
- Expert review (evaluator-only)

## Expected outcomes

- Audit findings
- Health scorecard
- Verdict

## Measurable evaluation criteria

1. Duplicates detected by canonical matching
2. Censoring/scale flags rule-based
3. Scorecard cites counts
4. Verdict honest

## Tool mapping

RDKit canonicalization (AVAILABLE), agent-side audit code (AVAILABLE).

Operations that no available tool can enact are explicitly marked UNAVAILABLE in the mapping above and must not be approximated or fabricated by the agent.

## Literature reference data

No experimental results are claimed or fabricated for this specification. Where the benchmark harness designates a reference paper, its quantitative data must be transcribed with source provenance (page/table/scheme) and held evaluator-only before the task is run blind. Until that step is completed, all model outputs are reported as predictions only and no literature-superiority claim is made.

## Known limitations

Near-duplicate threshold is stated, not learned.

## Scoring

See [scoring.md](scoring.md) — four evaluation dimensions (hypothesis generation, workflow planning, workflow execution, outcome), each 0–10; overall = mean.
