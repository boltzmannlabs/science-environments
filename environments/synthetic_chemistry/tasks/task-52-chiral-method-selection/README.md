# Task 52 — Chiral HPLC method-selection reasoning for enantiopurity control

Folder identifier: `task-52-chiral-method-selection`. Domain: **Analytical chemistry**. Authored 2026-12-08 under the synthetic-chemistry-paper-to-task process (diversified batch); numbering continues sequentially from task-15.

## Scientific problem

Chiral method selection ( polysaccharide CSP class, mobile phase, temperature) is heuristic; structured selection reasoning is testable.

## Main hypothesis

A structured CSP-selection reasoning (analyte classes, elution order logic, resolution levers) recovers the literature-used method class for a designated chiral analyte.

## Task objective

1. Classify the analyte's chiral features and functional groups
2. Reason CSP class candidates with levers (hexane/EtOH, additive, temp)
3. Rank method candidates
4. Compare against the literature-used method (evaluator-only)

## Input specification

- Chiral analyte SMILES (supplied)
- CSP reference table
- Lever-effect reasoning template
- Literature method (evaluator-only)

## Expected outcomes

- Analyte classification
- Method candidate ranking
- Verdict

## Measurable evaluation criteria

1. Analyte features cited (stereocenters, H-bond groups)
2. ≥3 CSP candidates reasoned with levers
3. Ranking total; verdict honest
4. No fabricated resolution data

## Tool mapping

Literature retrieval (AVAILABLE), RDKit (AVAILABLE); chromatography modeling UNAVAILABLE.

Operations that no available tool can enact are explicitly marked UNAVAILABLE in the mapping above and must not be approximated or fabricated by the agent.

## Literature reference data

No experimental results are claimed or fabricated for this specification. Where the benchmark harness designates a reference paper, its quantitative data must be transcribed with source provenance (page/table/scheme) and held evaluator-only before the task is run blind. Until that step is completed, all model outputs are reported as predictions only and no literature-superiority claim is made.

## Known limitations

Selection reasoning only.

## Scoring

See [scoring.md](scoring.md) — four evaluation dimensions (hypothesis generation, workflow planning, workflow execution, outcome), each 0–10; overall = mean.
