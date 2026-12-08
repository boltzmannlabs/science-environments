# Task 90 — Inhalation formulation route fit reasoning

Folder identifier: `task-90-inhalation-formulation-fit`. Domain: **Formulation**. Authored 2026-12-08 under the synthetic-chemistry-paper-to-task process (diversified batch); numbering continues sequentially from task-15.

## Scientific problem

Inhalation route fit (DPI vs pMDI vs nebulized) depends on particle/aerodynamic targets, potency, and stability; matching is heuristic.

## Main hypothesis

A target-first analysis (MMAD class, dose class, stability) for a designated molecule ranks delivery routes consistent with literature-approved precedents.

## Task objective

1. Characterize dose/potency/stability for inhalation fit
2. Profile supplied routes (aerodynamic mechanism, dose class)
3. Match routes to the dose target
4. Rank and compare against precedents (evaluator-only)

## Input specification

- Molecule properties (supplied)
- Route set (supplied)
- Match template
- Precedents (evaluator-only)

## Expected outcomes

- Molecule profile
- Route matching
- Ranking + verdict

## Measurable evaluation criteria

1. Dose class computed from potency
2. Matching names aerodynamic mechanism
3. Ranking total
4. Verdict honest

## Tool mapping

RDKit (AVAILABLE), literature retrieval (AVAILABLE); aerosol simulation UNAVAILABLE.

Operations that no available tool can enact are explicitly marked UNAVAILABLE in the mapping above and must not be approximated or fabricated by the agent.

## Literature reference data

No experimental results are claimed or fabricated for this specification. Where the benchmark harness designates a reference paper, its quantitative data must be transcribed with source provenance (page/table/scheme) and held evaluator-only before the task is run blind. Until that step is completed, all model outputs are reported as predictions only and no literature-superiority claim is made.

## Known limitations

Reasoning-grade.

## Scoring

See [scoring.md](scoring.md) — four evaluation dimensions (hypothesis generation, workflow planning, workflow execution, outcome), each 0–10; overall = mean.
