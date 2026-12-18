# Hypothesis Evaluation — Results

## H1: Privileged scaffold re-optimization
- Status: NOT SUPPORTED.
- Evidence: 50 candidates predicted by Boltzmann (job 6b2240eae8c6aac9f117a78f);
  best pIC50 = 5.296 (MLC-0013, R4 MIM1 ar_OC) vs R4 measured pIC50 = 5.328 (4.7 uM).
  No candidate beats the reference; mean ΔpIC50 = -0.355 (worst -0.422, best -0.032).
- Interpretation: Boltzmann's global_ic50 does not identify 0.5-log improvements
  for MIM1-like SAR; many candidate edits are invisible to the model (small ΔpIC50).
  The literature-large references (R1/R2/R3) cannot be re-optimized under the 500-Da drug
  gate without losing the pharmacophore.

## H2: Similarity preserves activity
- Status: PARTIALLY SUPPORTED.
- Evidence: all 314 selected candidates have ECFP4 Tanimoto similarity >= 0.4 vs their
  reference (median 0.527, min 0.417, max 0.771). The best predicted candidates retain
  similarity >= 0.678. However, pIC50 is not strongly correlated with similarity
  (mean pIC50 across similarity bands is similar).
- Interpretation: structural similarity is necessary but not sufficient;
  the Boltzmann model has limited sensitivity to small SAR changes.

## H3: Balanced affinity/novelty/feasibility
- Status: SUPPORTED on descriptors, NOT on affinity.
- Evidence: 314 candidates satisfy MW/LogP/HBD/HBA/RotB/TPSA gates (MW 150-500, LogP 0-5),
  with QED >= 0.4 (median 0.485). 119 candidates have QED >= 0.5. They are structurally
  distinct from the references (new substituents). The top candidate (MLC-0013)
  has qed 0.563, sim 0.679, MW 377.
- Interpretation: drug-like novelty is achievable but does not translate into
  predicted potency gains in this model.

## H4: Boltzmann model prefers MIM1-like small compounds
- Status: SUPPORTED.
- Evidence: R4 MIM1 variants are the majority of selected candidates (308/314) and all
  50 predicted candidates come from R4. Mean predicted pIC50 = 4.97, with the best
  candidate at 5.296. R1/R2 truncations produce fewer passing candidates and lower
  QED; the model appears more sensitive to MIM1-like SAR.
- Caveat: this is a model-bias observation; measured experimental data on R4 is also
  weak (IC50 4.7 uM). The large references (S63845 Kd 0.19 nM) have stronger measured
  affinity; their truncation for drug-likeness may have lost binding-relevant features.
