# Task 011 - Ceritinib SNAr Scale-Up: DoE Plan (RUN-001, plan-only)

- Generated: 2026-12-21 11:35 UTC | Branch: `agent-scientist/tasks-007-011-run-2026-12-21`
- **Status: PLAN ONLY.** No response values, optima, or yields are claimed. No validated public
  ceritinib DoE dataset exists (task README source status). This plan transfers the *design structure*
  of Wall et al., ACS Catal. 2025, 15, 8885-8893 (verified worked example: thiooxime-ester
  condensation, 9-run matrix) to the declared SNAr case. Methodology precedent only - the worked
  example's chemistry is NOT ceritinib chemistry and its numbers are NOT transferred.
- Reaction (from declared SMILES; note the README label "2,4-dichloropyrimidine" is actually the
  2,5-isomer `Clc1cnc(Cl)nc1` - data-integrity finding, documented in gaps_and_limitations.md):
  `Clc1cnc(Cl)nc1` + `CC(C)S(=O)(=O)c1ccccc1N` -> C2 mono-SNAr adduct
  `CC(C)S(=O)(=O)c1ccccc1Nc1ncc(Cl)cn1` (forward job 6b29003ffaa59badf9a9b8ca: top-1 exact match).

## 1. Objectives

1. Map the mono-SNAr selectivity landscape (mono vs bis-adduct) over the executable factor window.
2. Identify a robust region (not a point optimum) for scale-up, per the task's scale-up objective.
3. Link impurity-relevant factors to the platform impurity job's 5 flagged candidates
   (6b2900585c4dde010aadbf66) for future experimental follow-up.

## 2. Factors and ranges (blind plan predictions - justified, not measured)

| # | Factor | Range | Justification |
|---|--------|-------|---------------|
| X1 | Temperature | 20-60 degC | model condition top-1 anchor 20-30 degC (Cs2CO3/dioxane, doc_id 6b290054866179278596d189); SNAr class chemistry tolerates heating to ~60 degC for the mono-adduct |
| X2 | Aniline equivalents | 1.0-1.5 | excess suppresses bis-SNAr on the remaining C-Cl but raises di-aryl impurity; window straddles stoichiometric point |
| X3 | Base (Cs2CO3) equivalents | 1.0-2.0 | model top-1 base; HCl scavenging needs >=1 equiv; excess mild for carbonate |
| X4 | Water | 0-10 vol% (in dioxane) | SNAr class sensitivity: water promotes hydrolysis of the surviving C-Cl (impurity-relevant) |
| X5 | Concentration | 0.5-2.0 M | scale-up dimension; solubility-limited upper bound |
| X6 | Time | 1-24 h | conversion plateau expected; long times risk bis-adduct |

All ranges are **plan predictions** from class chemistry + the model condition output. None are
experimentally verified in this run.

## 3. Design and run-count justification

- **Stage 1 - screening:** 2^(6-2) resolution-IV fractional factorial = 8 runs + 3 center points =
  **11 runs**. Justification: 6 factors cannot be screened in a 2^6 full factorial within the
  Wall et al. precedent scale (their verified matrix was 9 runs); resolution IV estimates all main
  effects + 2-factor interactions clear of 3-factor confounding, at 8 runs; center points give
  curvature + pure-error estimates.
- **Stage 2 - response surface:** face-centered CCD (or D-optimal) on the <=3 factors significant at
  Stage 1: 2^3 factorial + 6 axial + 4 center = **13 runs** (worst case); fewer if only 2 factors
  carry over (2^2 + 4 axial + 4 center = 8).
- **Stage 3 - confirmation:** **2-3 runs** at the predicted robust region (duplicate + center).
- **Total: 26-27 runs** (11 + 13 + 3 worst case; 21-22 best case). Within the spirit of the
  Wall et al. precedent (small, structured matrices) while covering 6 factors.

## 4. Responses (BLANK - to be filled by future experimental work)

| Response | Method | Stage 1 result | Stage 2 result |
|---|---|---|---|
| Conversion (HPLC) | - | BLANK | BLANK |
| Mono:bis selectivity | HPLC | BLANK | BLANK |
| Isolated yield | - | BLANK | BLANK |
| Impurity load vs platform-flagged classes | LC-MS | BLANK | BLANK |

## 5. Analysis plan (pre-registered)

- Stage 1: main effects + 2FI on resolution-IV estimates; Pareto screening; curvature check from
  center points.
- Stage 2: quadratic model on significant factors; contour overlays; robust-region selection by
  desirability (target: conversion high, bis-selectivity low, impurity load low).
- Stage 3: confirmation runs inside predicted CI; if outside, one model-revision cycle.

## 6. Risks and known unknowns

- Bis-adduct at high T / excess aniline (X1 x X2 interaction expected).
- Hydrolysis of the surviving C-Cl at high water (X4) - directly links to impurity job classes.
- Solubility ceiling at high concentration (X5).
- The condition model's Suzuki-prior bias (4/10 candidates flagged "no Pd", doc_id
  6b290054866179278596d189) means the platform gave no base/solvent screening beyond Cs2CO3/dioxane;
  the DoE must explore base/solvent space experimentally if Stage 1 shows sensitivity.

## 7. Non-claims

- No DoE was executed. No response, optimum, yield, or design-matrix outcome is reported.
- Wall et al. numbers (9-run matrix, thiooxime-ester yields) are NOT applied to ceritinib chemistry.
- The 30.99% predicted yield and 0.80 feasibility (doc_id 6b290054866179278596d189) are model
  estimates, kept separate from any future experimental value.
