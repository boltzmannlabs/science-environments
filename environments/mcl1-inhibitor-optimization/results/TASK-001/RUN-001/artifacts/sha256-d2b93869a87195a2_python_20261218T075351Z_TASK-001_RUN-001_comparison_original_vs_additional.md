# Original vs Additional Validation — Comparison

## Original Validation Phase (validation_phase/) Verdicts

| Hypothesis | Original Verdict |
|-----------|------------------|
| H1: ≥0.5 log-unit improvement over MIM1 | NOT SUPPORTED — no candidate beats MIM1 |
| H2: Structural variants retain similarity | PARTIALLY SUPPORTED |
| H3: Drug-likeness gates passed | SUPPORTED |
| H4: Candidates distinguishable from reference | SUPPORTED (on descriptors) |

## Additional Validation Phase (this phase) Findings

| Check | Original | Additional | Change |
|------|----------|------------|--------|
| Boltzmann pIC50 | 4.906–5.296 (mean 4.973) | unchanged | none |
| Docking score | NOT AVAILABLE | 51 docked poses, -5.662 to -6.664 | NEW |
| H-bond interactions | NOT AVAILABLE | 0–3 per pose; MIM1: 1 | NEW |
| MIM1 dock score | NOT AVAILABLE | -6.219 kcal/mol | NEW |
| Candidates better than MIM1 | 0/50 (pIC50) | 13/50 (docking score) | CHANGED |
| Best docking candidate | (not computed) | MLC-0013 (-6.664) | NEW |
| Best combined candidate | MLC-0013 (pIC50 5.296, sim 0.679) | MLC-0013 (dock -6.664, pIC50 5.296) | CONFIRMED |
| Optimization objective | NOT achieved | NOT improved — no candidate ≥0.5 log-unit improvement on any metric | UNCHANGED |

## Key Trajectory

1. Original pipeline (Step 1-11): Boltzmann predictions show no candidate beats MIM1
2. Validation phase (Step 19): Independent re-verification confirms Boltzmann predictions; truncation assessment; no structural pose analysis possible
3. Additional phase (this step): Docking reveals 13/50 candidates with better-than-MIM1 scores, but the improvement is small (max -0.445 kcal/mol) and does NOT represent a predicted potency gain of 0.5 log units (≈0.69 kcal/mol under a 10-fold IC50 relationship)
4. Boltzmann pIC50 remains the most informative potency predictor (its measured reference for MIM1 is 4.7 µM, and its candidates cluster tightly around 5.0)

## Conclusion

The original optimization conclusion (H1 not supported) is unchanged. Docking adds supporting evidence for rank #1 (MLC-0013) but no candidate satisfies the 0.5-log improvement objective. The optimization objective remains NOT achieved.
