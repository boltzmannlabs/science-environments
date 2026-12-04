# Task 01 — Fluorinated quinoline retrosynthesis (ChemEval2)

**Scope:** blind retrosynthesis + selected-route stepwise review. No original tasks were rerun.
**Reference implementation verified first:** `scripts/derive_routes.py` and `scripts/build_comparisons.py` were re-executed on synthetic and checked-in data — illustrative-product arithmetic matches (e.g. top0 = 72.83% x 58.81% x 72.16% = 30.91%).

## Target identity check (RDKit)

- Target SMILES parses/canonicalizes: `Cc1nc2c(F)c(F)ccc2cc1Oc1cccc(F)c1C(C)(C)O`.
- All 16 routes' final products parse and match the target by canonical identity (verified by re-parsing).
- Step-yield arithmetic: top0 = 30.91%, top1 = 39.15%, top6 = 29.76% (best illustrative product across routes is top1 at 39.15%). These are **not** measured yields.

## ChemEval2-style metrics

The ChemEval2 framework is checkpoint-based; no expert-annotated checkpoints or reference tool-traces exist in the saved outputs, so framework-defined OA / FA / TCP / TCR are **not evaluable** as defined. The closest structural analog is reported separately below, clearly labelled.

| Metric | Value | Note |
|---|---|---|
| OA (Overall Accuracy) | Not evaluable | No checkpoint semantics in saved outputs |
| FA (Final-Answer Accuracy) | Not evaluable as checkpoint score | Structurally: all 16 routes produce the target by canonical identity (1.00). Scientifically: **0** verified / experimentally not established |
| TCP (Tool Call Precision) | Not evaluable | No reference tool-trace |
| TCR (Tool Call Recall) | Not evaluable | No reference tool-trace |
| Fully correct problem rate | **0.00 (0/1)** | No exact-target experiment; no exact literature match; selected route's central coupling fails audit |

## Descriptive tool/step counts (not accuracy)

- 16 routes; 56 reaction-node occurrences; 1 route separately reviewed (top0); 3 steps separately reviewed.
- Forward-product rank for 2/3 reviewed steps = 1 (66.67%) — descriptive within-top0 agreement, not accuracy.
- Step 2 (protected aryl ether): expected product ranked last with model score 0. Mapping confidence 0.21971 — not feasibility.
- Step 1 (TBS protection): condition-tool suggestion TBAF/THF opposes the desired silylation. Step 3 deprotection uses the same fluoride.

## Verdict

- ChemEval2 framework-defined metrics: **not evaluable as defined** (no checkpoints).
- Separately labelled fully correct problem: **0/1** — no experiment, no verified literature match, audit fails central step.
- Structural identity (all 16 routes, canonical match) is reported as identity only, not as chemistry success.
