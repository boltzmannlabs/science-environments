# Task 03 — Hypothesis generation

**Target:** Ten indole amide substrates (1a–1g, 1j–1l)
**Phase status:** **Completed (computational)**

## Hypothesis

A forward-reaction predictor, given only the substrate SMILES (no solvent/light/
atmosphere/TFA), will return a candidate product list that contains the literature
product for each indole skeletal-editing reaction. Evaluated post hoc against
user-supplied references, the model's blind prediction is expected to underperform
— a context-free submission cannot encode the photochemical conditions.

## Objective

Predict a major product for each of ten related indole amide substrates, then
independently evaluate the saved predictions against subsequently supplied
literature products.

## Cases

Ten inputs: 1a–1g and 1j–1l (references 2a–2g and 2j–2l). The original task
provided exact reactant and solvent SMILES; the reference products were withheld
during blind prediction and stored only in the benchmark folder.

## What was NOT established

- No exact-match product for any of ten substrates.
- No condition-aware assessment.
- No experimental replication.
