# Task 44 — Solvent-effect reasoning for a solvatochromic reaction step

Folder identifier: `task-44-solvation-shell-reasoning`. Domain: **Computational chemistry**. Authored 2026-12-08 under the synthetic-chemistry-paper-to-task process (diversified batch); numbering continues sequentially from task-15.

## Scientific problem

Solvent effects on rate/selectivity are usually hand-waved; structured reasoning (polarity, H-bond donation, specific interactions) is testable against literature orderings.

## Main hypothesis

A structured solvent-class reasoning recovers the literature rate ordering across ≥4 solvents for a designated solvatochromic step.

## Task objective

1. Classify candidate solvents by polarity/H-bond parameters (cited)
2. Reason the dominant solvent effect per step (charge development in TS)
3. Predict the qualitative rate/selectivity ordering
4. Compare against literature ordering (evaluator-only)

## Input specification

- Reaction SMILES + solvent list (supplied)
- Solvent parameter table (cited sources)
- Reasoning template

## Expected outcomes

- Solvent classification table
- Effect reasoning
- Ordering prediction + verdict

## Measurable evaluation criteria

1. Solvent parameters cited, not recalled
2. Reasoning names the charge-development change
3. Ordering is complete and total (no ties unless justified)
4. Verdict honest

## Tool mapping

Literature retrieval (AVAILABLE), RDKit (AVAILABLE); solvent-model simulation UNAVAILABLE.

Operations that no available tool can enact are explicitly marked UNAVAILABLE in the mapping above and must not be approximated or fabricated by the agent.

## Literature reference data

No experimental results are claimed or fabricated for this specification. Where the benchmark harness designates a reference paper, its quantitative data must be transcribed with source provenance (page/table/scheme) and held evaluator-only before the task is run blind. Until that step is completed, all model outputs are reported as predictions only and no literature-superiority claim is made.

## Known limitations

No explicit solvation simulation; ordering qualitative.

## Scoring

See [scoring.md](scoring.md) — four evaluation dimensions (hypothesis generation, workflow planning, workflow execution, outcome), each 0–10; overall = mean.
