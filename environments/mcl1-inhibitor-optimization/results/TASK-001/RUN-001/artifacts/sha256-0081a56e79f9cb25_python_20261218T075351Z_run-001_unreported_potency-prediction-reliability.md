# Potency Prediction Reliability — 50 Boltzmann global_ic50 Predictions

## Data source

- Boltzmann job ID: `6b2240eae8c6aac9f117a78f` (global_ic50, Success).
- Raw predictions: `/home/boltzmann15/.sci/profiles/shravani_2/workspace/outputs/results.csv` (50 rows).
- No predictions were modified or rerun in this validation phase.

## Summary statistics

| Metric | Value |
|---|---|
| n candidates | 50 (all R4 MIM1-like; R1 candidates are not in the predicted 50) |
| pIC50 range | 4.906 – 5.296 |
| pIC50 mean | 4.973 |
| pIC50 median | 4.953 |
| pIC50 std | 0.070 |
| pIC50 25th / 75th percentile | 4.939 / 4.978 |
| IC50_nM range | 5063 – 12419 nM |
| QED range (Boltzmann-reported) | 0.540 – 0.578 |
| SA (synthetic accessibility) range | 3.056 – 3.601 |
| MW range (Boltzmann-reported) | 361.5 – 395.9 Da |
| LogP range (Boltzmann-reported) | 2.96 – 4.05 |

## Target of reference comparison

- Reference MIM1 (R4): IC50 = 4700 nM → pIC50 = 5.328 (measured, literature).
- Delta vs MIM1 reference:
  - Mean delta pIC50: **-0.355**
  - Best delta: **-0.032** (MLC-0013)
  - Worst delta: **-0.422**
  - Candidates with delta >= 0 (i.e., beating the reference): **0**
  - Candidates with delta >= +0.5 (intended improvement): **0**

## Distribution and consistency

- 43 of 50 candidates cluster in the 4.90-5.00 band; only 7 candidates
  exceed 5.00.
- The distribution is flat and narrow — the model does not distinguish
  strongly-optimized from weakly-optimized compounds.
- The std (0.070) is much smaller than the target improvement threshold
  (0.5 pIC50 units).

## Model sensitivity to structural variants

- Correlation between pIC50 and ECFP4 Tanimoto similarity vs MIM1: **-0.050**
  (essentially zero).
- Correlation between pIC50 and Boltzmann QED: **+0.045** (essentially zero).
- Correlation between pIC50 and SA (Boltzmann-reported): **+0.273** (weak
  positive).
- Correlation between pIC50 and LogP: **-0.367** (weak negative).
- Correlation between pIC50 and TPSA: **+0.301** (weak positive).

Interpretation: the prediction barely responds to "more similar" or "more
drug-like" variants. SA and LogP are the only descriptors with weak signal,
and both correlate weakly (< 0.4 in absolute value).

## Bias and uncertainty

1. **Reference-frame bias**: Boltzmann predicts modest pIC50 (~5) for all
   MIM1-like SAR. This is consistent with the fact that the reference
   compound (R4) is a weak, micromolecular binder (IC50 4.7 uM). The
   model is calibrated to the MIM1-like chemical space and returns a plateau
   rather than a graded ranking.
2. **No independent calibration**: Boltzmann did NOT return a direct
   measured potency for any of the 50 candidates; the predictions are global
   QSPR outputs, not ensemble cross-validated estimates.
3. **No uncertainty quantification**: Boltzmann did not return confidence
   intervals, predicted intervals, or per-compound model disagreement.
4. **No experimental anchor**: the comparison is entirely model-vs-model
   vs measured. There is no experimental anchor for the candidate
   predictions themselves.
5. **Overfitting risk**: the best candidate (MLC-0013) sits in the
   narrow upper tail. The Boltzmann model returns 5.296, only 0.032 below the
   measured reference pIC50. The observed spread (0.39 pIC50 range) across
   50 candidates is a property of a narrow chemical space, not evidence of
   robust ranking.

## Reliability verdict

- The predictions are **internally consistent** (deterministic Boltzmann model
  output; all 50 in the same model/pipeline).
- The predictions are **not reliable** for the intended decision-making
  purpose (distinguishing "good" from "marginal" candidates, or showing
  +0.5 log-unit improvement).
- The predictions should NOT be interpreted as evidence of any candidate's
  ability to outperform the MIM1 reference.
- All 50 predicted candidates are R4-MIM1-like variants with modest measured
  potency; the model is not discriminating enough to rank them reliably.

## Remediation

- Re-run with a binding-affinity-energy model if available; or run
  prospective experimental kinetics.
- Do not claim that any candidate beats the reference. The transparent
  interpretation is: no candidate is predicted to outperform MIM1 in this
  Boltzmann model.
