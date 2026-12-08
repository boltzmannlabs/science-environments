# Task 92 — Ophthalmic formulation stability/preservative reasoning

Folder identifier: `task-92-ophthalmic-formulation-reasoning`. Domain: **Formulation**. Authored 2026-12-08 under the synthetic-chemistry-paper-to-task process (diversified batch); numbering continues sequentially from task-15.

## Scientific problem

Ophthalmic formulations face sterility/preservative tension with corneal toxicity and API stability; choices are under-reasoned.

## Main hypothesis

A constraint analysis (API stability classes, preservative compatibility, tonicity/pH windows) for a designated candidate ranks preservative strategies consistent with literature precedents.

## Task objective

1. Characterize API stability and solubility constraints
2. Profile preservative options (efficacy class, irritation class)
3. Match preservative strategy to constraints
4. Rank and compare against precedents (evaluator-only)

## Input specification

- API properties (supplied)
- Preservative set (supplied)
- Constraint template
- Precedents (evaluator-only)

## Expected outcomes

- Constraint profile
- Preservative matching
- Ranking + verdict

## Measurable evaluation criteria

1. Constraints cover stability + tolerability
2. Matching cites preservative classes
3. Ranking total
4. Verdict honest

## Tool mapping

RDKit (AVAILABLE), literature retrieval (AVAILABLE); sterility testing UNAVAILABLE.

Operations that no available tool can enact are explicitly marked UNAVAILABLE in the mapping above and must not be approximated or fabricated by the agent.

## Literature reference data

No experimental results are claimed or fabricated for this specification. Where the benchmark harness designates a reference paper, its quantitative data must be transcribed with source provenance (page/table/scheme) and held evaluator-only before the task is run blind. Until that step is completed, all model outputs are reported as predictions only and no literature-superiority claim is made.

## Known limitations

Reasoning-grade.

## Scoring

See [scoring.md](scoring.md) — four evaluation dimensions (hypothesis generation, workflow planning, workflow execution, outcome), each 0–10; overall = mean.
