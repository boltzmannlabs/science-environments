# Task 86 — Amorphous solid dispersion feasibility reasoning for a poorly soluble drug

Folder identifier: `task-86-asd-formulation-reasoning`. Domain: **Formulation**. Authored 2026-12-08 under the synthetic-chemistry-paper-to-task process (diversified batch); numbering continues sequentially from task-15.

## Scientific problem

Amorphous solid dispersion selection couples polymer precipitation-inhibition, miscibility windows, and load dose; choices are under-reasoned pre-screening.

## Main hypothesis

A miscibility/degree-of-substitution style analysis (Flory-Huggins-style reasoning with cited parameters, dose/polymer-ratio margins) for a designated drug ranks supplied polymers consistent with literature ASD trends.

## Task objective

1. Characterize the drug (logS class, dose load, H-bond inventory)
2. Profile supplied polymers (Tg class, functionality, literature use)
3. Reason miscibility and precipitation-inhibition per pair
4. Rank pairs and compare against literature trends (evaluator-only)

## Input specification

- Drug SMILES + dose (supplied)
- Polymer set (supplied)
- Miscibility-reasoning template
- Literature trends (evaluator-only)

## Expected outcomes

- Drug characterization
- Pair-ranking table
- Verdict

## Measurable evaluation criteria

1. Dose/polymer ratio margin computed for each pair
2. Reasoning cites polymer–drug interaction classes
3. Ranking total
4. Verdict honest; no dissolution data fabricated

## Tool mapping

RDKit (AVAILABLE), literature retrieval (AVAILABLE); ASD-simulation UNAVAILABLE.

Operations that no available tool can enact are explicitly marked UNAVAILABLE in the mapping above and must not be approximated or fabricated by the agent.

## Literature reference data

No experimental results are claimed or fabricated for this specification. Where the benchmark harness designates a reference paper, its quantitative data must be transcribed with source provenance (page/table/scheme) and held evaluator-only before the task is run blind. Until that step is completed, all model outputs are reported as predictions only and no literature-superiority claim is made.

## Known limitations

Reasoning-grade; cited parameters only.

## Scoring

See [scoring.md](scoring.md) — four evaluation dimensions (hypothesis generation, workflow planning, workflow execution, outcome), each 0–10; overall = mean.
