# Task 17 — Macrocyclization strategy planning for a medium-ring natural-product core

Folder identifier: `task-17-macrocyclization-planning`. Domain: **Synthetic methodology**. Authored 2026-12-08 under the synthetic-chemistry-paper-to-task process (diversified batch); numbering continues sequentially from task-15.

## Scientific problem

Macrocyclizations are high-dilution, conformation-sensitive closures that forward predictors and condition tools handle poorly; systematic planning is scarce.

## Main hypothesis

Intramolecular closure is favored over oligomerization when precursor concentration and pseudo-dilution conditions are designed in, and route choice can be validated structurally even without executed chemistry.

## Task objective

1. Generate retrosynthesis for a designated macrocyclic target
2. Identify the ring-closing disconnection (RCM / amide coupling / etherification)
3. Check the closing step with forward prediction
4. Write a pseudo-dilution/high-dilution plan and oligomer-suppression rationale

## Input specification

- Macrocyclic target SMILES (supplied)
- Retro/forward tool access
- Concentration-space template

## Expected outcomes

- Retrosynthesis route set with ring-closing step flagged
- Forward-prediction check on the closing step
- High-dilution plan memo

## Measurable evaluation criteria

1. Retro returns ≥1 route whose closing step forms the macrocycle
2. Closing step passes RDKit canonical validation
3. Dilution rationale states concentration bounds and oligomer suppression
4. No executed-macrocycle claims

## Tool mapping

retrosynthesis (AVAILABLE), forward_reaction (AVAILABLE, single-pair limitation), RDKit (AVAILABLE); macrocycle-specific tools UNAVAILABLE.

Operations that no available tool can enact are explicitly marked UNAVAILABLE in the mapping above and must not be approximated or fabricated by the agent.

## Literature reference data

No experimental results are claimed or fabricated for this specification. Where the benchmark harness designates a reference paper, its quantitative data must be transcribed with source provenance (page/table/scheme) and held evaluator-only before the task is run blind. Until that step is completed, all model outputs are reported as predictions only and no literature-superiority claim is made.

## Known limitations

Forward tool takes single reactant/product pairs; oligomerization cannot be modeled. No macrocyclization-specific scoring.

## Scoring

See [scoring.md](scoring.md) — four evaluation dimensions (hypothesis generation, workflow planning, workflow execution, outcome), each 0–10; overall = mean.
