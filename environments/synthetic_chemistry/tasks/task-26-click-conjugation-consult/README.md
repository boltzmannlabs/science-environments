# Task 26 — CuAAC/triage: triazole-linked conjugate planning and impurity prediction

Folder identifier: `task-26-click-conjugation-consult`. Domain: **Synthetic methodology**. Authored 2026-12-08 under the synthetic-chemistry-paper-to-task process (diversified batch); numbering continues sequentially from task-15.

## Scientific problem

CuAAC conjugation carries copper toxicity, alkyne homocoupling, and ligand-impurity risks that must be planned around for bioconjugates.

## Main hypothesis

Forward/impurity tools recover the triazole product and homocoupling byproduct class, while conjugate-purity strategy must be agent-authored.

## Task objective

1. Run forward prediction for the designated alkyne–azide pair
2. Run impurity prediction on the same pair
3. Classify expected impurity classes (homocoupling, reduced azide, Cu carryover)
4. Write a purge/quality strategy memo

## Input specification

- Alkyne + azide SMILES (supplied)
- Impurity-class taxonomy
- Reference paper (evaluator-only)

## Expected outcomes

- Triazole product prediction
- Impurity predictions
- Purge/quality strategy memo

## Measurable evaluation criteria

1. Top-1 product is the 1,4-triazole (RDKit substructure check)
2. ≥1 impurity class predicted matches homocoupling or is honestly absent
3. Strategy covers Cu removal and azide reduction
4. No fabricated impurity percentages

## Tool mapping

forward_reaction (AVAILABLE), impurity_prediction (AVAILABLE), RDKit (AVAILABLE).

Operations that no available tool can enact are explicitly marked UNAVAILABLE in the mapping above and must not be approximated or fabricated by the agent.

## Literature reference data

No experimental results are claimed or fabricated for this specification. Where the benchmark harness designates a reference paper, its quantitative data must be transcribed with source provenance (page/table/scheme) and held evaluator-only before the task is run blind. Until that step is completed, all model outputs are reported as predictions only and no literature-superiority claim is made.

## Known limitations

Impurity predictions uncalibrated for CuAAC; percentages not meaningful.

## Scoring

See [scoring.md](scoring.md) — four evaluation dimensions (hypothesis generation, workflow planning, workflow execution, outcome), each 0–10; overall = mean.
