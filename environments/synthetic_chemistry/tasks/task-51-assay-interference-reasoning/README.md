# Task 51 — Assay interference triage for a screening campaign

Folder identifier: `task-51-assay-interference-reasoning`. Domain: **Analytical chemistry**. Authored 2026-12-08 under the synthetic-chemistry-paper-to-task process (diversified batch); numbering continues sequentially from task-15.

## Scientific problem

Assay interference (fluorescence, aggregation, reactivity, solubility) masquerades as activity; triage rules are inconsistent across campaigns.

## Main hypothesis

A rule-based interference triage (structural alerts + physicochemical windows) on a supplied hit list recovers the campaign's confirmed false-positive set better than activity-only ranking.

## Task objective

1. Apply structural interference alerts to a supplied hit list
2. Apply physicochemical windows (aggregation/solubility proxies)
3. Classify hits: likely-true / likely-interference / uncertain
4. Compare against confirmed FP set (evaluator-only)

## Input specification

- Hit list (supplied)
- Alert rule set (documented)
- Window definitions
- Confirmed FP set (evaluator-only)

## Expected outcomes

- Classification report
- Per-hit rule citations
- Verdict vs FP set

## Measurable evaluation criteria

1. 100% of hits classified; uncertain bucket defined
2. Each flag cites alerts/windows
3. Verdict honest (recovery of FP set stated)
4. No activity data invented

## Tool mapping

RDKit (AVAILABLE), rule engine (agent code, AVAILABLE).

Operations that no available tool can enact are explicitly marked UNAVAILABLE in the mapping above and must not be approximated or fabricated by the agent.

## Literature reference data

No experimental results are claimed or fabricated for this specification. Where the benchmark harness designates a reference paper, its quantitative data must be transcribed with source provenance (page/table/scheme) and held evaluator-only before the task is run blind. Until that step is completed, all model outputs are reported as predictions only and no literature-superiority claim is made.

## Known limitations

Rules are heuristics; orthogonal assays unmodeled.

## Scoring

See [scoring.md](scoring.md) — four evaluation dimensions (hypothesis generation, workflow planning, workflow execution, outcome), each 0–10; overall = mean.
