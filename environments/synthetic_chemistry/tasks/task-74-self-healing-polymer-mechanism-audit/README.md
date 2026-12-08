# Task 74 — Self-healing polymer mechanism audit

Folder identifier: `task-74-self-healing-polymer-mechanism-audit`. Domain: **Materials chemistry**. Authored 2026-12-08 under the synthetic-chemistry-paper-to-task process (diversified batch); numbering continues sequentially from task-15.

## Scientific problem

Self-healing claims (extrinsic vs intrinsic) are often mechanistically vague; audits against actual chemistry are rare.

## Main hypothesis

A mechanism-chemistry consistency audit (claimed mechanism vs repeat-unit reactivity) flags the same unsupported claims as expert review on a supplied claim set.

## Task objective

1. Parse supplied self-healing claims + polymer structures
2. Check each claim against repeat-unit chemistry (dynamic bonds, mobility)
3. Classify claims: supported / plausible-with-conditions / unsupported
4. Compare against expert adjudication (evaluator-only)

## Input specification

- Claims + structures (supplied)
- Mechanism reference
- Expert adjudication (evaluator-only)

## Expected outcomes

- Per-claim audit table
- Classification
- Verdict

## Measurable evaluation criteria

1. Every claim audited
2. Dynamic-bond chemistry cited per claim
3. Classification rules stated
4. Verdict honest

## Tool mapping

RDKit (AVAILABLE), reasoning templates (AVAILABLE); healing simulation UNAVAILABLE.

Operations that no available tool can enact are explicitly marked UNAVAILABLE in the mapping above and must not be approximated or fabricated by the agent.

## Literature reference data

No experimental results are claimed or fabricated for this specification. Where the benchmark harness designates a reference paper, its quantitative data must be transcribed with source provenance (page/table/scheme) and held evaluator-only before the task is run blind. Until that step is completed, all model outputs are reported as predictions only and no literature-superiority claim is made.

## Known limitations

Reasoning-grade audit.

## Scoring

See [scoring.md](scoring.md) — four evaluation dimensions (hypothesis generation, workflow planning, workflow execution, outcome), each 0–10; overall = mean.
