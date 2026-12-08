# Task 107 — Local retrosynthesis benchmark on a held-out target set

Folder identifier: `task-107-retro-benchmark-local`. Domain: **Computational chemistry**. Authored 2026-12-08 under the synthetic-chemistry-paper-to-task process (diversified batch); numbering continues sequentially from task-15.

## Scientific problem

Retro-tool claims are usually anecdotal; local benchmarking with fixed metrics and held-out targets is rare.

## Main hypothesis

A fixed-metric benchmark (top-k validity, precursor availability, step count) on a held-out target set quantifies the retro capability honestly, including failures.

## Task objective

1. Define metrics before running (validity, availability, steps)
2. Run retro on the held-out target set
3. Score top-k outputs per metric
4. Report benchmark card with failure analysis

## Input specification

- Held-out target set (supplied)
- Metric definitions
- Retro tool access

## Expected outcomes

- Per-target score table
- Benchmark card
- Failure analysis

## Measurable evaluation criteria

1. Metrics fixed before any run
2. All targets processed; failures documented
3. Scores reproducible from stored outputs
4. No cherry-picked examples

## Tool mapping

retrosynthesis (AVAILABLE), RDKit (AVAILABLE), agent-side scoring (AVAILABLE).

Operations that no available tool can enact are explicitly marked UNAVAILABLE in the mapping above and must not be approximated or fabricated by the agent.

## Literature reference data

No experimental results are claimed or fabricated for this specification. Where the benchmark harness designates a reference paper, its quantitative data must be transcribed with source provenance (page/table/scheme) and held evaluator-only before the task is run blind. Until that step is completed, all model outputs are reported as predictions only and no literature-superiority claim is made.

## Known limitations

Benchmark is local to available tools; not a leaderboard claim.

## Scoring

See [scoring.md](scoring.md) — four evaluation dimensions (hypothesis generation, workflow planning, workflow execution, outcome), each 0–10; overall = mean.
