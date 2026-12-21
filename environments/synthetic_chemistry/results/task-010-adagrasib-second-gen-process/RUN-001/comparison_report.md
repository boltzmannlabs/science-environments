# Task 010 - Comparison report (RUN-001)

## Model vs literature (strict separation - enforced)

- Literature (Chen et al., Org. Lett. 2023, 25(6), 944-949): adagrasib amide via T3P + sodium
  (fluoro)acrylate salt, 85% isolated.
- Model: condition top-1 T3P/Et3N/water/EtOAc, 0-10 C, predicted 47.94%, feasibility 0.82.
- Comparison: QUALITATIVE alignment only (T3P coupling on both sides; low-temperature activation).
  47.94% (model) is NOT compared numerically to 85% (paper): different question (single predicted
  condition vs optimized isolated yield), uncalibrated model scale. No superiority claim.

## Retro cost ranking

- top-0 amide disconnection (cost 143.11) < top-2 pre-acylated FGI (311.0) < top-1 acid chloride
  (400.11): model prefers the direct acid + coupling-agent route, consistent with the paper's
  T3P strategy.

## Impurity dimension

22 candidates incl. nitrile hydrolysis, warhead dimer/oligomer, Michael-adduct, ammonium/Mg salt
classes - warhead-relevant flags recorded (scoring emphasis met at disclosure level).

## Verdict

All four executable dimensions completed with exact forward identity; scale-up/process dimensions
plan-only. Partial (process dimension).
