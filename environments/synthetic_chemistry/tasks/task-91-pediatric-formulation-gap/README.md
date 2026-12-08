# Task 91 — Pediatric dosage-form gap analysis

Folder identifier: `task-91-pediatric-formulation-gap`. Domain: **Formulation**. Authored 2026-12-08 under the synthetic-chemistry-paper-to-task process (diversified batch); numbering continues sequentially from task-15.

## Scientific problem

Pediatric development inherits adult formulations that often cannot be split, crushed, or dose-adjusted safely; gap analysis is structured inconsistently.

## Main hypothesis

A form-gap analysis (splitting score, crushing matrix, dose-range fit, excipient neonatal constraints) for a designated adult product predicts the same gaps as the supplied pediatric assessment.

## Task objective

1. Assess the adult product's manipulability (tablet class, coating, matrix)
2. Check dose-range fit for pediatric weight bands
3. Screen excipients against pediatric constraints
4. Report gaps and mitigation options; compare against the supplied assessment (evaluator-only)

## Input specification

- Adult product description (supplied)
- Pediatric constraint table
- Supplied assessment (evaluator-only)

## Expected outcomes

- Manipulability assessment
- Gap list + mitigations
- Verdict

## Measurable evaluation criteria

1. Every manipulability axis assessed
2. Excipient screen cites constraints
3. Gaps specific and mitigation-linked
4. Verdict honest; no dosing prescriptions beyond analysis

## Tool mapping

Reasoning templates (AVAILABLE), literature retrieval (AVAILABLE); compounding UNAVAILABLE.

Operations that no available tool can enact are explicitly marked UNAVAILABLE in the mapping above and must not be approximated or fabricated by the agent.

## Literature reference data

No experimental results are claimed or fabricated for this specification. Where the benchmark harness designates a reference paper, its quantitative data must be transcribed with source provenance (page/table/scheme) and held evaluator-only before the task is run blind. Until that step is completed, all model outputs are reported as predictions only and no literature-superiority claim is made.

## Known limitations

Analysis only; not medical advice.

## Scoring

See [scoring.md](scoring.md) — four evaluation dimensions (hypothesis generation, workflow planning, workflow execution, outcome), each 0–10; overall = mean.
