# Task 88 — Long-acting injectable reachability reasoning for a candidate molecule

Folder identifier: `task-88-li-reachability-reasoning`. Domain: **Formulation**. Authored 2026-12-08 under the synthetic-chemistry-paper-to-task process (diversified batch); numbering continues sequentially from task-15.

## Scientific problem

LI reachability depends on molecule size/crystallinity, release-window targets, and platform fit; candidate triage is informal.

## Main hypothesis

A platform-fit analysis (diffusion/erosion windows, size constraints, durability class) for a designated molecule ranks supplied LI platforms consistent with literature precedents.

## Task objective

1. Characterize the molecule for LI fit (solubility, MW class, stability)
2. Profile supplied platforms (release mechanism, duration class)
3. Match platforms to the duration target
4. Rank and compare against literature precedents (evaluator-only)

## Input specification

- Molecule SMILES + properties (supplied)
- Platform set (supplied)
- Fit template
- Literature precedents (evaluator-only)

## Expected outcomes

- Molecule profile
- Platform matching
- Ranking + verdict

## Measurable evaluation criteria

1. Profile covers solubility/MW/stability
2. Matching names duration mechanism
3. Ranking total
4. Verdict honest

## Tool mapping

RDKit (AVAILABLE), literature retrieval (AVAILABLE); release simulation UNAVAILABLE.

Operations that no available tool can enact are explicitly marked UNAVAILABLE in the mapping above and must not be approximated or fabricated by the agent.

## Literature reference data

No experimental results are claimed or fabricated for this specification. Where the benchmark harness designates a reference paper, its quantitative data must be transcribed with source provenance (page/table/scheme) and held evaluator-only before the task is run blind. Until that step is completed, all model outputs are reported as predictions only and no literature-superiority claim is made.

## Known limitations

Reasoning-grade.

## Scoring

See [scoring.md](scoring.md) — four evaluation dimensions (hypothesis generation, workflow planning, workflow execution, outcome), each 0–10; overall = mean.
