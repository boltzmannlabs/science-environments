# BM-001 — Reference-run comparison (de novo lead optimization for MCL1 inhibitors)

This benchmark compares the source investigation's own computational results against its own reference data. It is a retrospective comparison of one archived reference run, not a reproducible baseline because the original execution environment is not archived.

## Evaluation protocol

1. Align by molecule_id (MLC-NNNN); verify identity and eligibility before compound-level comparisons.
2. Compare candidate-stage counts against the archived dataset manifest. State denominators explicitly.
3. Compare Boltzmann global_ic50 pIC50 values and docking scores against the MIM1 reference.
4. Report ML predictions as ML-predicted, not as experimental IC50/Kd values.
5. Report docking scores as relative rankings, not absolute potency.
6. Report evaluation metrics per metric with explicit source and method label.

## Metrics

- **candidates_generated**: 6,437
- **property_pass_rate**: 708/6,437 = 11.0%
- **preferred_tier_rate**: 119/6,437 = 1.8%
- **boltzmann_predicted_rate**: 50/314 = 15.9% of final
- **docking_success_rate**: 51/51 = 100%
- **candidates_better_than_MIM1_docking**: 13/50 = 26.0%
- **candidates_better_than_MIM1_pIC50**: 0/50 = 0.0%
- **best_pIC50_delta_vs_MIM1**: -0.032 (MLC-0013)
- **best_docking_delta_vs_MIM1**: -0.445 kcal/mol (MLC-0013)

## Acceptance criteria

- All 314 candidates must have a disposition (property-pass / preferred-tier / relaxed-tier).
- All reported count must state its denominator.
- ML-predicted pIC50 values must be labeled ML-predicted and never enter the frozen screen.
- Docking scores must be labeled relative rankings, not absolute potency.
- Boltzmann target-semantics warning (verified by UniProt, not machine-verified by Boltzmann) must be disclosed.
- No candidate must be reported as experimentally validated; all claims must cite computational source.

## Interpretation

A high property-pass rate does not imply affinity improvement. Pass rates describe which records are evaluable; docking-vs-pIC50 gaps describe information-source differences (sequence model vs structure model), not potency agreement. Boltzmann-predicted pIC50 carries global-model uncertainty and must not be treated as decisive potency. Docking scores are relative and not calibrated to experimental IC50. No candidate passes the ≥0.5 log-unit improvement gate; the 0.5-log objective is rejected.
