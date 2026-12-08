# Task 18 — Photocatalytic bond-forming step: product and condition prediction

Folder identifier: `task-18-photochemical-route-prediction`. Domain: **Synthetic methodology**. Authored 2026-12-08 under the synthetic-chemistry-paper-to-task process (diversified batch); numbering continues sequentially from task-15.

## Scientific problem

Photoredox couplings depend on catalyst, photosensitizer and wavelength; tools trained on thermal chemistry may misrank them.

## Main hypothesis

Forward prediction on photoredox substrates still recovers the major covalent product, while condition tools need explicit photocatalyst constraints to be useful.

## Task objective

1. Run forward prediction on a designated photoredox substrate pair
2. Compare predicted product with the literature-reported photoproduct (evaluator-only)
3. Recommend conditions with photocatalyst fixed vs free
4. Report wavelength/photosensitizer handling explicitly

## Input specification

- Photoredox substrate SMILES pair (supplied)
- Literature reference (evaluator-only)
- Condition-constraint template

## Expected outcomes

- Predicted product SMILES + confidence
- Condition sets (fixed vs free photocatalyst)
- Photochemistry handling memo

## Measurable evaluation criteria

1. Top-1 prediction structurally validated with RDKit
2. Fixed-catalyst condition run differs visibly from free-catalyst run or the sameness is disclosed
3. Photochemistry limits stated (no photon-flux modeling)
4. No yield claims

## Tool mapping

forward_reaction (AVAILABLE), condition_recommendation (AVAILABLE, photocatalyst handling unverified), RDKit (AVAILABLE); photophysics UNAVAILABLE.

Operations that no available tool can enact are explicitly marked UNAVAILABLE in the mapping above and must not be approximated or fabricated by the agent.

## Literature reference data

No experimental results are claimed or fabricated for this specification. Where the benchmark harness designates a reference paper, its quantitative data must be transcribed with source provenance (page/table/scheme) and held evaluator-only before the task is run blind. Until that step is completed, all model outputs are reported as predictions only and no literature-superiority claim is made.

## Known limitations

No light-intensity, wavelength or quantum-yield modeling. Condition tool may ignore photocatalyst identity.

## Scoring

See [scoring.md](scoring.md) — four evaluation dimensions (hypothesis generation, workflow planning, workflow execution, outcome), each 0–10; overall = mean.
