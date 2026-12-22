# Final Scientific Assessment — MCL1 Small-Molecule Inhibitor Optimization

## Original hypothesis (H1)

**Hypothesis 1: Structural modifications on a privileged MCL1 scaffold can
improve predicted affinity while preserving binding interactions.**
- Measurable criterion: predicted pIC50 improvement >= 0.5 log units over
  the corresponding parent molecule, similarity >= 0.4 vs the reference.

**Verdict: NOT SUPPORTED.**
- The 50 candidates predicted by Boltzmann global_ic50 have pIC50 in the
  4.906-5.296 range (mean 4.973, std 0.070).
- None beats the MIM1 reference (pIC50 5.328, measured). The best candidate
  (MLC-0013) is 0.032 pIC50 units WORSE; the mean difference is -0.355.
- The intended 0.5-log-improvement criterion was not achieved.

## Strategy and pipeline

- 4 literature references (R1 S63845 Kd 0.19 nM; R2 MIK665 IC50 1.81 nM;
  R3 A-1210477 Ki 0.454 nM; R4 MIM1 IC50 4.7 uM)
- R1/R2 truncated for drug-likeness (Computationaly; not literature compounds)
- 6,437 variants generated via rule-based aromatic substitution engine
  (scripts/perturb.py)
- 708 property-pass; 314 single-fragment final candidates
- 50 candidates submitted to Boltzmann global_ic50
- Boltzmann job 6b2240eae8c6aac9f117a78f completed (~1 min 19 s, Success)

## Reference comparison

- Reference MIM1 (R4, the only reference that passes drug-likeness):
  MW 347.4 Da, pIC50 5.328 (measured).
- All 50 predicted candidates are R4-like; 0 R1/R2-like candidates are in
  the top 50. R1/R2 truncated references exceed the QED/MW gates (R1 0.443,
  R2 0.411).
- The 6 R1 candidates (all with no pIC50 prediction) are all worse than
  the reference by definition (they are not predicted at all).

## Drug-likeness and filtering results

- MW 150-500 Da: all 50 candidates pass (361.5-395.9)
- LogP 0-5: all 50 (2.96-4.05)
- HBD 0-5: all 50 (3)
- HBA 0-10: all 50 (6-7)
- RotB 0-10: all 50 (3-4)
- TPSA 20-140 Å²: all 50 (90.3-114.1)
- QED >= 0.5: all 50 pass (0.540-0.578)
- Similarity >= 0.4 vs reference: all 50 pass (0.448-0.679)
- Lipinski Rule of Five: all pass on Boltzmann-reported values.

## Potency prediction results

- Mean pIC50: 4.973 (std 0.070)
- Distribution: 4.90-5.30 for all 50; 43 of 50 in the 4.90-5.00 band
- Best: MLC-0013 (pIC50 5.296, QED 0.563, ECFP4 sim 0.679 vs MIM1)
- Mean delta vs MIM1: -0.355
- Best delta: -0.032
- Worst delta: -0.422
- 0 candidates with delta >= 0
- No candidates with +0.5 log-improvement

## Structural validation

- No PDB structure of human MCL1 in complex with a small molecule. All
  available MCL1 PDB structures are BH3-peptide complexes.
- No small-molecule MCL1 reference PDB is available to dock against.
- Docking cannot be performed. Descriptor-level structural analysis
  (ECFP4 Tanimoto) was completed and is reported.
- Structural validation: NOT feasible in this session. Only descriptor
  checks were completed.

## Independent validation

- QED/Lipinski re-computation: all 50 pass.
- RDKit-based descriptor check: top candidates are modest-QED, MW-modest,
  with modest similarity to MIM1.
- ECFP4 Tanimoto: top candidate (MLC-0013) at 0.679; other top candidates at
  0.448-0.704.
- No alternative potency model is available in this session; Boltzmann is the
  only potency model used.
- Independent validation does NOT confirm superior potency.

## Limitations and sources of error

1. Boltzmann global_ic50 is a global QSPR model with no binding-pose or
   interaction analysis.
2. The model does not discriminate strongly in the MIM1-like SAR space — the
   spread across 50 candidates is narrow (0.39 pIC50 range).
3. The Boltzmann model's calibration is unverified; the measured reference
   IC50 4.7 uM is consistent with the model but does not confirm
   accuracy for candidates.
4. The R1/R2 truncation is unverified.
5. No experimental anchor for any candidate.
6. No independent confidence interval for any prediction.

## Optimal practical recommendation

- Do NOT claim any candidate beats the MIM1 reference.
- Do NOT claim the study is ready for final reporting without
  experimental validation.
- The 314 property-pass candidates are a valid seed library for future
  structure-guided optimization.
- Recommended next steps:
  - Prospective experimental IC50 measurement for MLC-0013 and the top
    2-3 candidates.
  - Docking against human MCL1 (BH3 groove) using PDB structures (e.g. 3KZ0,
    3KJ0) — requires an installed docking tool.
  - FEP for the top candidate — requires a docked pose and FEP software.
  - Consider mutating a wider set of substructures beyond A/B (halogens,
    aryl-thio substitutions) guided by the descriptor-level analysis.

## Whether the research is ready for final reporting

- Scientific conclusions are limited to a descriptive account of a failed
  affinity-improvement objective.
- The research is ready to report as a transparent negative result: no
  candidate in the 50-candidate set improves over MIM1 in the
  Boltzmann-predicted pIC50.
- The data are preserved in `validation_phase/` for future work.
- The research is not ready for a final publication or clinical claim.
- Experimental validation is REQUIRED before any claim of inhibition.
