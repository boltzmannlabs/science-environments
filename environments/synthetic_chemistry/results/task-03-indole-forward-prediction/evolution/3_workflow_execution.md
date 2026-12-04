# Task 03 — Workflow execution

**Phase status:** **Completed (historical)**

## What was executed

1. Ten separate historical `forward_reaction` jobs, each with substrate as `target_mol`.
2. Frozen predictions (no reference sent back).
3. Post-hoc evaluation against user-supplied references: RDKit identity + Morgan Tanimoto.
4. Manual transcription of all 297 candidate entries (29 + 28 + 31 + 30 + 29 + 30 + 30 + 30 + 30 + 30).
5. SI PDF extraction (`pdftotext -layout`); reaction/product assignments substantiated.

## Recorded tool calls

| Stage | Tool/method | Status |
|---|---|---|
| Prediction | Boltzmann `forward_reaction` (historical) | completed |
| Identity | RDKit | completed |
| Similarity | Morgan radius-2/2048-bit Tanimoto | completed |
| SI review | pdftotext | completed |

## Execution notes

- Model calls contained only substrate SMILES, not dioxane, TFA, light or atmosphere.
- No subsequent prediction rerun after references were disclosed.
- No prediction rerun after disclosure.
