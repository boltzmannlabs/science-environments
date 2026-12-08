# Task 55 — Reference-standard qualification reasoning (purity/water/residual solvent)

Folder identifier: `task-55-reference-standard-qualification`. Domain: **Analytical chemistry**. Authored 2026-12-08 under the synthetic-chemistry-paper-to-task process (diversified batch); numbering continues sequentially from task-15.

## Scientific problem

Reference-standard qualification combines assay, water, residual solvents, and impurity limits into one decision; teams document inconsistently.

## Main hypothesis

A monograph-logic qualification pass on a supplied CoA dataset reaches the same qualify/reject decisions as the supplied expert adjudication.

## Task objective

1. Parse supplied CoA data (assay, water, solvents, impurities)
2. Apply limit logic per monograph-style rules
3. Compute uncertainty-aware margins
4. Reach qualify/reject/uncertain decisions with evidence

## Input specification

- CoA dataset (supplied)
- Limit rules (documented)
- Uncertainty treatment rules
- Expert adjudication (evaluator-only)

## Expected outcomes

- Per-analyte limit table
- Margin computations
- Decisions + evidence

## Measurable evaluation criteria

1. Every CoA line addressed
2. Margins computed with stated uncertainty treatment
3. Decisions traceable to rules
4. Verdict vs expert adjudication honest

## Tool mapping

Agent-side calculations (AVAILABLE); LIMS integration UNAVAILABLE.

Operations that no available tool can enact are explicitly marked UNAVAILABLE in the mapping above and must not be approximated or fabricated by the agent.

## Literature reference data

No experimental results are claimed or fabricated for this specification. Where the benchmark harness designates a reference paper, its quantitative data must be transcribed with source provenance (page/table/scheme) and held evaluator-only before the task is run blind. Until that step is completed, all model outputs are reported as predictions only and no literature-superiority claim is made.

## Known limitations

Decisions are advisory; official qualification needs the full lab record.

## Scoring

See [scoring.md](scoring.md) — four evaluation dimensions (hypothesis generation, workflow planning, workflow execution, outcome), each 0–10; overall = mean.
