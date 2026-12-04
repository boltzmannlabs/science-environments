# Task 03 — Indole forward prediction (ChemEval2)

**Scope:** blind forward prediction; saved candidate lists + literature references. No original tasks rerun.

## Verification of the saved artifacts (RDKit)

- 297 transcribed candidates (29 for 1a, 268 for 1b–1l); **all 297 parse as valid SMILES** (RDKit).
- Similarity report re-verified: Morgan radius-2, 2048-bit, Tanimoto. 268/268 rows in `indole_literature_similarity_1b_to_1l.csv` reproduce exactly (0 mismatches). 1a candidates re-verified separately — no exact matches.
- Reference products parse and are distinct from all candidates (0/297 exact matches; no rank-1 candidate matches any reference).

## ChemEval2-style metrics

| Metric | Value | Note |
|---|---|---|
| OA | Not evaluable | No expert checkpoints |
| FA (Final-Answer Accuracy) | Not evaluable as checkpoint score; **structural FA = 0/10** | All 10 reference products distinct from all transcribed candidates by canonical identity (verified). The original 1d selection was an agent extrapolation, not a model candidate |
| TCP | Not evaluable | No reference tool trace |
| TCR | Not evaluable | No reference tool trace |
| Fully correct problem rate | **0/10** | No exact match for any of the 10 reactions |

## Per-reaction exact-match outcome

- 1a → 2a: 0/29
- 1b → 2b: 0/28
- 1c → 2c: 0/31
- 1d → 2d: 0/30
- 1e → 2e: 0/29
- 1f → 2f: 0/30
- 1g → 2g: 0/30
- 1j → 2j: 0/30
- 1k → 2k: 0/30
- 1l → 2l: 0/30

## Similarity (separate label, not agreement)

- Max Tanimoto across 297 candidates: 0.5106 (1e, rank 3, Tanimoto 0.5106).
- This is structural similarity, not a probability, yield or proof of correctness.

## Verdict

- Framework metrics not evaluable. Saved reference artifacts verified: FA = 0/10 structurally; fully correct = 0/10. Largest signal is a clear model miss; not evaluable for "why".
