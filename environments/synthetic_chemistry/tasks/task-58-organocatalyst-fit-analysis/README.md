# Task 58 — Enamine/iminium organocatalyst fit analysis

Folder identifier: `task-58-organocatalyst-fit-analysis`. Domain: **Catalysis**. Authored 2026-12-08 under the synthetic-chemistry-paper-to-task process (diversified batch); numbering continues sequentially from task-15.

## Scientific problem

Organocatalyst choice (proline-type vs amine vs Brønsted acid) depends on substrate class and rate-limiting step; selection is underdocumented.

## Main hypothesis

A substrate-class + mechanism-step analysis for a designated aldehyde/ketone predicts the literature organocatalyst family.

## Task objective

1. Classify the substrate (enolizable? sterically hindered? electronic)
2. Reason the rate-limiting step per catalyst family
3. Rank catalyst families
4. Compare against literature catalyst (evaluator-only)

## Input specification

- Substrate SMILES (supplied)
- Catalyst-family reference
- Step-reasoning template
- Literature catalyst (evaluator-only)

## Expected outcomes

- Substrate classification
- Family ranking
- Verdict

## Measurable evaluation criteria

1. Classification uses structural tests (SMARTS)
2. Step reasoning distinguishes families
3. Ranking total
4. Verdict honest

## Tool mapping

RDKit (AVAILABLE), condition_recommendation (AVAILABLE, contrast), literature retrieval (AVAILABLE); organocatalyst model UNAVAILABLE.

Operations that no available tool can enact are explicitly marked UNAVAILABLE in the mapping above and must not be approximated or fabricated by the agent.

## Literature reference data

No experimental results are claimed or fabricated for this specification. Where the benchmark harness designates a reference paper, its quantitative data must be transcribed with source provenance (page/table/scheme) and held evaluator-only before the task is run blind. Until that step is completed, all model outputs are reported as predictions only and no literature-superiority claim is made.

## Known limitations

No rate prediction; family-level advice.

## Scoring

See [scoring.md](scoring.md) — four evaluation dimensions (hypothesis generation, workflow planning, workflow execution, outcome), each 0–10; overall = mean.
