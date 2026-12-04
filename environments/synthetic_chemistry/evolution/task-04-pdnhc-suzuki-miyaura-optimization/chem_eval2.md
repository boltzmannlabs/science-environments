# Task 04 — Pd-NHC Suzuki-Miyaura (ChemEval2)

**Scope:** blind optimization (product prediction, retrosynthesis, conditions, Pd-NHC design, loading-aware yield). No original tasks rerun.

## Verification of saved artifacts (RDKit)

- Target `COc1ccc(-c2ccc(C(F)(F)F)cc2)cc1` parses and canonicalizes identically to input (verified).
- Forward top-1 candidate canonicalizes to the target — exact match, score 1.0, feasibility 0.9934.
- Route R1–R5 reactants all parse (verified); R2 (Suzuki, with the exact supplied reactant pair) is the only compatible-with-initial-reactants route; others (R1,R3,R4,R5) use different precursor pairs.
- 9 impurity candidates all parse (verified). Side-product modes recorded; no experimental yields.
- 4 of 5 recovered PDNHC routes (R1,R3,R4,R5) are NOT compatible with the supplied reactant pair — the model's own route set underperforms against the direct branch (which is kept separately).

## ChemEval2-style metrics

| Metric | Value | Note |
|---|---|---|
| OA | Not evaluable | No checkpoints |
| FA (Final-Answer Accuracy) | Not evaluable as checkpoint; **structural FA = 1/1** | Top-1 product matches target (forward_reaction job `6b053cb88e07760a3d1b14c9`) |
| TCP | Not evaluable | No reference tool-traces |
| TCR | Not evaluable | No reference tool-traces |
| Fully correct problem rate | **0.00** | 0 experimental targets validated; Pd-NHC design not experimentally validated; loading-aware campaign created but zero measurements |

## Descriptive tool/step metrics

- 4 `retrosynthesis` jobs (1 done, 5 routes): 5 routes recovered; R2 exact-pair compatibility noted; 3 routes are Suzuki, 2 are Negishi.
- 4 `forward_reaction` jobs: 1 done (top-1 = target); others for context.
- 4 `impurity_prediction` jobs: 1 done (9 candidates); others not relevant.
- 4 `condition_recommendation` jobs: 3 failed (HTTP 429), 1 succeeded (10 conditions, 3 distinct yield values, 1 recommended C1).
- 2 `parrot` (external) jobs: 1 done (15 predictions, not adopted); 1 unavailable (license-gated).
- 2 `reaction_optimizer` (local) jobs: 1 done (1944 candidates, 8 recommendations); 1 done (144 loading-aware candidates, 9 predictions, yield blind).

## Verdict

- Framework metrics not evaluable. Separately labelled fully correct: 0/1 (no experiment). Structural top-1 match = 1, but not chemistry success. Loading-aware yield model cannot differentiate loadings — yield is loading-blind (identical across 0.5 and 5 mol% for same catalyst/base).
