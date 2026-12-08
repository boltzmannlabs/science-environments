# Task 39 — Docking-pose plausibility audit without a docking engine

Folder identifier: `task-39-docking-pose-plausibility`. Domain: **Computational chemistry**. Authored 2026-12-08 under the synthetic-chemistry-paper-to-task process (diversified batch); numbering continues sequentially from task-15.

## Scientific problem

Docking poses are often accepted without geometric audit; hydrogen-bond geometry and clash checks catch many bad poses cheaply.

## Main hypothesis

A rule-based pose audit (H-bond distance/angle, clash, buried polar atoms) reproduces the expert-annotated bad-pose list on a supplied pose set.

## Task objective

1. Parse a supplied pose set (PDB/SDF with protein contacts described)
2. Apply H-bond geometry, clash, and desolvation rules
3. Flag suspicious poses with per-rule evidence
4. Compare flags against the expert bad-pose annotation (evaluator-only)

## Input specification

- Pose set + contact descriptions (supplied)
- Geometry rule thresholds
- Expert annotation (evaluator-only)

## Expected outcomes

- Per-pose audit table
- Flag list with rule citations
- Verdict vs annotation

## Measurable evaluation criteria

1. Every pose audited; none skipped
2. Flags cite fired rules with measured values
3. Verdict match/partial/miss stated
4. No docking claims (audit only)

## Tool mapping

RDKit + geometry checks (agent code, AVAILABLE); docking engine UNAVAILABLE.

Operations that no available tool can enact are explicitly marked UNAVAILABLE in the mapping above and must not be approximated or fabricated by the agent.

## Literature reference data

No experimental results are claimed or fabricated for this specification. Where the benchmark harness designates a reference paper, its quantitative data must be transcribed with source provenance (page/table/scheme) and held evaluator-only before the task is run blind. Until that step is completed, all model outputs are reported as predictions only and no literature-superiority claim is made.

## Known limitations

Contact geometry given as text/SDF; no real structure-based scoring.

## Scoring

See [scoring.md](scoring.md) — four evaluation dimensions (hypothesis generation, workflow planning, workflow execution, outcome), each 0–10; overall = mean.
