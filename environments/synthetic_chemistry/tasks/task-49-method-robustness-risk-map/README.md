# Task 49 — Analytical method robustness risk map (factorial reasoning, instrument-level)

Folder identifier: `task-49-method-robustness-risk-map`. Domain: **Analytical chemistry**. Authored 2026-12-08 under the synthetic-chemistry-paper-to-task process (diversified batch); numbering continues sequentially from task-15.

## Scientific problem

Method-robustness factors (mobile-phase pH, column temp, flow, gradient steepness) interact; risk maps are usually qualitative.

## Main hypothesis

A structured factor-risk map with interaction reasoning for a supplied assay method identifies the same critical factors as the supplied validation report.

## Task objective

1. Enumerate method factors and their plausible ranges
2. Reason direction/magnitude of impact per response (resolution, tailing, area)
3. Identify interaction pairs with justification
4. Produce a risk map and proposed robustness study design

## Input specification

- Assay method description (supplied)
- Factor-range table
- Response list
- Validation-report findings (evaluator-only)

## Expected outcomes

- Factor-risk map
- Interaction analysis
- Robustness study design

## Measurable evaluation criteria

1. All factors mapped to all responses
2. Interactions justified mechanistically (≥2 pairs)
3. Study design references the risk map
4. No fabricated validation data

## Tool mapping

Reasoning templates (AVAILABLE); DoE software UNAVAILABLE (design is written).

Operations that no available tool can enact are explicitly marked UNAVAILABLE in the mapping above and must not be approximated or fabricated by the agent.

## Literature reference data

No experimental results are claimed or fabricated for this specification. Where the benchmark harness designates a reference paper, its quantitative data must be transcribed with source provenance (page/table/scheme) and held evaluator-only before the task is run blind. Until that step is completed, all model outputs are reported as predictions only and no literature-superiority claim is made.

## Known limitations

Design is a plan, not executed.

## Scoring

See [scoring.md](scoring.md) — four evaluation dimensions (hypothesis generation, workflow planning, workflow execution, outcome), each 0–10; overall = mean.
