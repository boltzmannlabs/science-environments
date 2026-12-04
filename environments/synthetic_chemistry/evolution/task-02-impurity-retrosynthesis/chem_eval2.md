# Task 02 — Impurity retrosynthesis (ChemEval2)

**Scope:** Impurity A/M (19 paths, 59 nodes) + recovered racemic ibuprofen parent (7 routes, 25 step comparisons). No original tasks rerun.

## Target identity checks (RDKit)

- Impurity A candidate SMILES: `CC(C)CC1=CC(=CC=C1)C(C)C(=O)O` (provisional; identity, stereo, form unconfirmed).
- Impurity M candidate SMILES: `CC(C)CC1=CC=C(C=C1)C(C)(C(=O)O)O` (provisional).
- Parent ibuprofen: `CC(C)Cc1ccc(cc1)C(C)C(=O)O` — all 7 recovered routes produce this canonical string (verified).

## ChemEval2-style metrics

| Metric | Value | Note |
|---|---|---|
| OA | Not evaluable | No expert checkpoints |
| FA | Not evaluable as checkpoint score; structurally 19/19 A/M routes + 7/7 racemic routes produce the target by canonical identity | Structural identity is reported separately |
| TCP | Not evaluable | No reference tool-traces |
| TCR | Not evaluable | No reference tool-traces |
| Fully correct problem rate | **0.00** | 0 exact step matches in any inspected literature; 1 analogous + 1 indirect multi-operation analogy; 23 not assessed |

## Per-case fully-correct accounting

- **Impurity A** (12 paths / 38 nodes): 12/12 provisional root matches; 9 nodes with missing listed element source; 0 with traceable citation; 0 with procedure. No literature route confirmed.
- **Impurity M** (7 paths / 21 nodes): 7/7 provisional root matches; 1 node missing listed element source; 0 with citation; 0 with procedure. Literature does not prove OH-retaining synthesis.
- **Racemic ibuprofen parent** (7 routes / 25 steps): 0 exact step matches; 1 analogous (top3 step 2, Boots US3385886A Example 4); 1 indirect multi-operation (top3 step 1); 1 possible missing O-source (top4 step 2); 23 not assessed.

## Verdict

- Framework-defined metrics not evaluable. Separately labelled fully correct problem rate: **0/4 cases** (0/3 computational cases for A/M/parent; osimertinib held identity, no generated export).
