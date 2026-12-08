# Task 61 — Single-atom catalyst site-identity audit

Folder identifier: `task-61-single-atom-catalyst-site-audit`. Domain: **Catalysis**. Authored 2026-12-08 under the synthetic-chemistry-paper-to-task process (diversified batch); numbering continues sequentially from task-15.

## Scientific problem

Single-atom catalyst papers often propose site identities (M–N4, M–O4, dual-atom) that supplied EXAFS/XANSS-type descriptions do not uniquely support.

## Main hypothesis

A coordination-number/ bond-length consistency audit against supplied spectroscopic descriptions rejects the same unsupported site assignments as expert review.

## Task objective

1. Parse supplied site-description evidence (bond lengths, coordination numbers)
2. Compare against candidate site geometries
3. Score each candidate's consistency
4. Report supported/rejected/ambiguous assignments with evidence

## Input specification

- Catalyst description + candidate sites (supplied)
- Evidence descriptions (supplied)
- Expert adjudication (evaluator-only)

## Expected outcomes

- Candidate scoring table
- Assignment verdicts
- Evidence-cited memo

## Measurable evaluation criteria

1. Every candidate scored against every evidence item
2. Verdicts traceable to specific values
3. Ambiguity allowed where evidence is genuinely insufficient
4. No fabricated spectra

## Tool mapping

Reasoning templates (AVAILABLE), agent-side checks (AVAILABLE); EXAFS-fitting service UNAVAILABLE.

Operations that no available tool can enact are explicitly marked UNAVAILABLE in the mapping above and must not be approximated or fabricated by the agent.

## Literature reference data

No experimental results are claimed or fabricated for this specification. Where the benchmark harness designates a reference paper, its quantitative data must be transcribed with source provenance (page/table/scheme) and held evaluator-only before the task is run blind. Until that step is completed, all model outputs are reported as predictions only and no literature-superiority claim is made.

## Known limitations

Evidence is textual; no quantitative EXAFS fitting.

## Scoring

See [scoring.md](scoring.md) — four evaluation dimensions (hypothesis generation, workflow planning, workflow execution, outcome), each 0–10; overall = mean.
