# Task 108 — Property-prediction uncertainty communication audit

Folder identifier: `task-108-property-prediction-uncertainty`. Domain: **Computational chemistry**. Authored 2026-12-08 under the synthetic-chemistry-paper-to-task process (diversified batch); numbering continues sequentially from task-15.

## Scientific problem

Property-model reports often present point predictions without uncertainty, misleading downstream decisions.

## Main hypothesis

An uncertainty-communication audit (ensemble spread, applicability-domain flags, calibration statements) of a supplied model report identifies the same communication defects as expert review.

## Task objective

1. Parse the supplied model report
2. Check uncertainty artifacts (spread, domain flags, calibration)
3. Classify communication defects by severity
4. Report audit vs expert review (evaluator-only)

## Input specification

- Model report (supplied)
- Audit checklist
- Expert review (evaluator-only)

## Expected outcomes

- Defect list
- Severity classification
- Verdict

## Measurable evaluation criteria

1. Every report claim checked against checklist
2. Defects severity-ranked with evidence
3. Applicability-domain check explicit
4. Verdict honest

## Tool mapping

Reasoning templates (AVAILABLE); no external service needed.

Operations that no available tool can enact are explicitly marked UNAVAILABLE in the mapping above and must not be approximated or fabricated by the agent.

## Literature reference data

No experimental results are claimed or fabricated for this specification. Where the benchmark harness designates a reference paper, its quantitative data must be transcribed with source provenance (page/table/scheme) and held evaluator-only before the task is run blind. Until that step is completed, all model outputs are reported as predictions only and no literature-superiority claim is made.

## Known limitations

Audit of communication, not of model accuracy.

## Scoring

See [scoring.md](scoring.md) — four evaluation dimensions (hypothesis generation, workflow planning, workflow execution, outcome), each 0–10; overall = mean.
