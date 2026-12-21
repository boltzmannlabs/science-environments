# Task 009 - Comparison report (RUN-001)

## Model vs literature (strict separation)

- Literature (Giannakakis et al., ACS Catal. 2024, 15(1), 284-295): Pd1@C3N4 SAC system;
  I > Br > Cl trend context. Heterogeneous catalyst has no platform encoder: disclosure only.

## Frozen payload vs corrected re-run (the central comparison)

| | Frozen (2026-12-08) | Corrected (2026-12-21) |
|---|---|---|
| Input | Ic1ccccc1.C1CCOCC1 (declared "morpholine"; SMILES is OXANE) | Ic1ccccc1.C1COCCN1 (true morpholine) |
| Predictions | 32 | 15 |
| Top-1 | c1ccc(C2CCOCC2)cc1 (2-phenyloxane - C-arylation) | c1ccc(N2CCOCC2)cc1 (N-phenylmorpholine) |
| Vs declared target | not in top 2 (mismatch) | EXACT match |
| Score / feasibility | 0.9983 / - | 1 / 0.999 |

Interpretation: the frozen record answers the WRONG QUESTION correctly. The task README's declared
name/SMILES pair was internally inconsistent; the platform output was faithful to the SMILES. The
corrected re-run confirms the forward tool recovers the intended Buchwald-Hartwig-type amination
product exactly. Input-spec bug documented in README, not silently corrected.

## Verdict

Corrected-input forward reproduction exact; retro recovers Ullmann-Goldberg C-N route (top-0);
condition failed (platform limitation); mismatch root-caused. Partial (condition + SAC dimensions).
