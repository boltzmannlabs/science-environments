# Task 06 — Results

**Phase status:** **Completed (computational); partial / NOT_EVALUABLE**

## Key metrics

| Metric | Value |
|---|---|
| Structures validated | 17/17 |
| Retrosynthesis routes | 55 (top route correct) |
| Forward top-1 exact match | Yes (score 0.99999998) |
| Condition candidates (Boltzmann) | 10 (all dioxane/water) |
| Local candidates | 480 |
| Diverse batch | 12 (DES 1:2/1:4/1:8 + green/conventional) |
| Frozen yields | 13 (8.1–72.0%; solvent-blind) |
| ICH Q3C exclusion | Unresolved (dioxane likely violation) |
| E-factor scenario | 22.54 (0% recovery); 3.29 (95%) |
| Self-assessed completion | ~43% (6/14) |

## Achievements

- Strongest result: structure and reaction recovery (forward + retrosynthesis).
- Catalyst family + base aligned with Table 2 dppf preference and Na₂CO₃.
- Condition-space coverage (all media, ratios, temps, times).
- Transparent uncertainty handling; no literature yield as campaign measurement.

## Gaps and failures

- No solvent ranking (SMILES-only tool; ReactionT5 blind).
- No DES top-3, no MAE, no green-vs-conventional claim.
- No selected green protocol; no impurity direction; no substrate scope.
- Blinding compromised (user yields disclosed before runs).
- Hazard classification incomplete.

## Improvements achieved

- Structure/reaction recovery is the most reliable positive outcome.
- Quantified model behavior (≤0.117 pp spread vs 39.73 pp across catalysts).
- E-factor sensitivity made explicit.

## Pending actions

1. Condition-aware yield model.
2. Preregistered 12-run batch execution with reviewed measurements.
3. Official ICH Q3C(R9) classifications.
4. Mass-balance / workup data; measured E-factor.

## Stage completion summary

| Stage | Status |
|---|---|
| Hypothesis generation | Complete |
| Workflow design | Complete |
| Workflow execution | Complete (historical; 1 condition failure) |
| Results | Complete (computational); partial / NOT_EVALUABLE |
