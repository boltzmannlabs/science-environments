# Task 71 — Polymer degradation pathway mapping for a service condition

Folder identifier: `task-71-polymer-degradation-pathway-map`. Domain: **Materials chemistry**. Authored 2026-12-08 under the synthetic-chemistry-paper-to-task process (diversified batch); numbering continues sequentially from task-15.

## Scientific problem

Polymer lifetime prediction starts with pathway mapping (hydrolysis, oxidation, UV), which is rarely structured from the repeat unit.

## Main hypothesis

A repeat-unit structural analysis for a designated polymer under a designated service environment predicts the dominant degradation pathways matching supplied aging data.

## Task objective

1. Analyze the repeat unit for labile bonds
2. Map pathways per service stressor (heat, O2, UV, humidity)
3. Rank pathways by dominance for the environment
4. Compare against supplied aging data (evaluator-only)

## Input specification

- Repeat-unit SMILES (supplied)
- Service-environment description (supplied)
- Pathway reference
- Aging data (evaluator-only)

## Expected outcomes

- Labile-bond map
- Pathway ranking
- Verdict

## Measurable evaluation criteria

1. All labile bonds identified (SMARTS)
2. Pathways tied to stressors specifically
3. Ranking cites environment factors
4. Verdict honest; no lifetime numbers fabricated

## Tool mapping

RDKit (AVAILABLE), literature retrieval (AVAILABLE); aging-simulation UNAVAILABLE.

Operations that no available tool can enact are explicitly marked UNAVAILABLE in the mapping above and must not be approximated or fabricated by the agent.

## Literature reference data

No experimental results are claimed or fabricated for this specification. Where the benchmark harness designates a reference paper, its quantitative data must be transcribed with source provenance (page/table/scheme) and held evaluator-only before the task is run blind. Until that step is completed, all model outputs are reported as predictions only and no literature-superiority claim is made.

## Known limitations

Reasoning-grade; no kinetic aging model.

## Scoring

See [scoring.md](scoring.md) — four evaluation dimensions (hypothesis generation, workflow planning, workflow execution, outcome), each 0–10; overall = mean.
