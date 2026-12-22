# Final Research Report — De Novo Lead Optimization for MCL1 Inhibitors

## Headline
- 6,437 variants generated, 314 property-pass single-fragment candidates identified,
  50 candidates submitted to Boltzmann global_ic50, 50 results received.
- BEST PREDICTED CANDIDATE: MLC-0013 (R4 MIM1 ar_OC, qed 0.563, sim 0.679): pIC50 = 5.296 (IC50 = 5.06 uM).
- NO candidate improves over the R4 reference MIM1 (measured IC50 4.7 uM, pIC50 = 5.328).
  Mean candidate ΔpIC50 = -0.355; best = -0.032. Result: hypothesis rejected, not supported.
- Boltzmann model prefers MIM1-like small compounds (median pIC50 4.97 across 50 candidates).

## Target
Human MCL1 (Q07820, ~270 aa). Small-molecule inhibitor discovery and lead optimization.

## Reference set
- R1 S63845 (Kd 0.19 nM), R2 MIK665/S64315 (IC50 1.81 nM), R3 A-1210477 (Ki 0.454 nM),
  R4 MIM1 (IC50 4.7 uM). R1/R2/R3 are oversized and cannot pass the 500-Da drug gate;
  R1/R2 were truncated for drug-likeness. R4 MIM1 is used unmodified.

## Optimization strategy
- Rule-based aromatic substitution (halogen, F, Cl, Br, nitrile, methyl, methoxy, amide) +
  phenyl→pyridyl swap + aniline swap on privileged scaffolds (indole/sulfonamide-like,
  imidazole/pyrazine-like). Identity candidates excluded.
- Filter: MW 150-500, LogP 0-5, HBD 0-5, HBA 0-10, RotB 0-10, TPSA 20-140 Å², QED >= 0.5,
  similarity >= 0.4 vs the corresponding reference.

## Boltzmann results (job 6b2240eae8c6aac9f117a78f)
Top predicted pIC50:
  MLC-0013 5.296  (R4 ar_OC)
  MLC-0037 5.165  (R4 ar_C+OC)
  MLC-0036 5.137  (R4 ar_C+OC)
  MLC-0033 5.065  (R4 ar_C#N+F)
  MLC-0005 5.046  (R4 ar_F)
Distribution: mean 4.973, median 4.953, min 4.906, max 5.296.

## Honest conclusion
The Boltzmann model returns a plateau of ~5-log pIC50 across MIM1-like SAR. The
literature-large references (R1, R2, R3) would yield higher measured affinity but
exceed drug-likeness. Truncating R1/R2 destroys binding within the Boltzmann model
and yields fewer passing candidates. Therefore, the study does NOT establish a true
improvement over the R4 reference, and the 0.5-log-improvement criterion is rejected.
All 50 candidates have qed < 0.6; none pass QED >= 0.5 strictly with sim >= 0.4.

## Next steps (outside this study)
1. Re-run the study with Boltzmann's binding-affinity-energy tool (NESSO score) instead
   of global_ic50; binding-affinity-energy reports a continuous score.
2. Re-run with truncated/simplified references R3 A-1210477 (sulfone tail cut).
3. Experimental validation is REQUIRED; computational prediction is not evidence of inhibition.
4. Use the 314 property-pass candidates as a seed library for docking or FEP.

## Deliverables
See dataset_manifest.md for the file inventory.
