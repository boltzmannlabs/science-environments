# Task 47 — LC-MS impurity identification from mass + fragment reasoning

Folder identifier: `task-47-lcms-impurity-id-reasoning`. Domain: **Analytical chemistry**. Authored 2026-12-08 under the synthetic-chemistry-paper-to-task process (diversified batch); numbering continues sequentially from task-15.

## Scientific problem

Impurity ID from LC-MS evidence is inference-heavy and error-prone without structured reasoning.

## Main hypothesis

A structured MS/MS reasoning pipeline (mass delta → plausible transformation classes → fragment consistency) narrows a supplied unknown impurity to a small candidate set containing the confirmed structure.

## Task objective

1. Parse supplied MS/MS evidence (precursor, fragments, RT shift)
2. Enumerate plausible transformation classes (oxidation, hydrolysis, dimerization...)
3. Score candidates by fragment consistency
4. Report a ranked candidate set with per-candidate evidence

## Input specification

- MS/MS evidence set (supplied)
- Transformation-class reference
- RT-shift context
- Confirmed structure (evaluator-only)

## Expected outcomes

- Candidate impurity table
- Evidence scoring
- Ranked ID proposal

## Measurable evaluation criteria

1. Candidate set non-empty and chemically plausible (all parse in RDKit)
2. Every candidate tied to ≥1 fragment or mass argument
3. Confirmed structure appears in the ranked set (verdict recorded)
4. No fabricated spectra

## Tool mapping

RDKit (AVAILABLE), mass-reasoning code (agent, AVAILABLE); spectral-library service UNAVAILABLE.

Operations that no available tool can enact are explicitly marked UNAVAILABLE in the mapping above and must not be approximated or fabricated by the agent.

## Literature reference data

No experimental results are claimed or fabricated for this specification. Where the benchmark harness designates a reference paper, its quantitative data must be transcribed with source provenance (page/table/scheme) and held evaluator-only before the task is run blind. Until that step is completed, all model outputs are reported as predictions only and no literature-superiority claim is made.

## Known limitations

No authentic standards; ID is hypothesis-grade.

## Scoring

See [scoring.md](scoring.md) — four evaluation dimensions (hypothesis generation, workflow planning, workflow execution, outcome), each 0–10; overall = mean.
