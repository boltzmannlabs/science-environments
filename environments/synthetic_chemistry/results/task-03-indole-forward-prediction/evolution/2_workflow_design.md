# Task 03 — Workflow design

**Phase status:** **Completed (designed and executed)**

## Planned workflow

| Phase | Planned work |
|---|---|
| 1. Submit substrate-only predictions | Ten `forward_reaction` calls (target_mol = substrate SMILES) |
| 2. Select one product per reaction ID | Agent selection recorded |
| 3. Freeze outputs | No reference product sent to predictor |
| 4. Post-hoc evaluation | RDKit canonical identity + Morgan Tanimoto similarity |

## Tools and methods planned

| Stage | Tool/method |
|---|---|
| Prediction | Boltzmann `forward_reaction` (historical) |
| Identity | RDKit canonical isomeric SMILES |
| Similarity | Morgan radius-2, 2048-bit fingerprints, Tanimoto |
| Literature reference | SI PDF (read-only), user-supplied references |

## Parameters / configuration

- Ten reactions (IDs 1a–1l).
- Each job submitted once; no re-run after disclosure.
- Solvent (dioxane) supplied as input but NOT encoded in model calls.
- SI pdf text extraction used; graphical structures not digitized.

## Explicit acceptance criteria

- Return one product per reaction.
- Measure exact molecular-graph matches to the reference product.
- Examine candidate lists and structural resemblance separately.
- Record evidence and missing conditions; do not treat similarity as a probability.
