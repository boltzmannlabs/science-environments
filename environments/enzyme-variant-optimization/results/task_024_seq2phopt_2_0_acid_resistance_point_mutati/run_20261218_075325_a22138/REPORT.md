# Report — task_024_seq2phopt_2_0_acid_resistance_point_mutati

## Scope

Shift the predicted pH_opt of Bacillus circulans GH11 xylanase (BCX, 1XNB / P09850, EC 3.2.1.8) downward for acidic bioprocessing, preserving the four protected catalytic/motif residues (E78, E172, Y69, Y80) and never exceeding 8 substitutions per variant.

## Methods

- Sequence generation: constrained single-mutation scan over all 181 eligible positions x 19 alternative amino acids (3439 singles) using public ESM-2 (esm2_t30_150M_UR50D, 150M, UR50D) to rank substitutions by whole-sequence mean log-likelihood delta. Local in-repo Python, GPU, no Boltzmann job.
- Round-2 revision (results-driven): combine the top Round-1 down-shifters into 2–3-site mutants, including acidic-surface additions (S2D, F48D, H156D) at surface positions identified by a CA-neighbourhood surface proxy (CA within 10 Å, excluding immediate neighbors, count <= 8).
- Property screening: `enz_prop_agent` (Boltzmann platform), property_name = pHPred (ensemble head), tmPred_enzymes (TemBERTure regression, 3 replicas), enzyme_solubility. Same method/settings/units/seed=0 on parent and every candidate.
- Primary metric: predicted pH_opt (pH units), direction = minimize. Secondary safeguards: tm_c (degC, maximize), solubility label.
- No MLDE. No held-out reference data. No benchmark winners consulted. No structures predicted for candidates (see Limitations).

## Parent baseline

- PARENT_BCX_1XNB: pH_opt = 6.3112, Tm_c = 57.49 degC (replica 1: 58.77, replica 2: 64.33, replica 3: 49.38), solubility = 1 / Soluble.
- Structural parent: 185-residue chain A (no HOH counted), CA-neighbourhood surface proxy identified 25 surface-like residues.

## Round-1 screening (top 10 ESM-2-ranked substitutions)

All 10 singles were soluble; none reached the 0.10 pH-unit margin (min |ΔpH_opt| = 0.026, max = 0.115).
Best single: S10_169M>P, ΔpH_opt = -0.1153.

## Round-2 revised candidates (results-driven)

Combined top Round-1 singles with acidic-surface additions. All 7 revised candidates improved predicted pH_opt vs parent (ΔpH_opt range -0.1353 to -0.2627), all soluble, Tm_c within 56.83–57.38 degC (≈ parent within ±0.6 degC).

Top revisions:
- R2_C07_132R>P+169M>P+156H>D — pH_opt 6.0485 (Δ = -0.2627), Tm_c 57.11, soluble.
- R2_C01_132R>P+169M>P+168V>P — pH_opt 6.0629 (Δ = -0.2483), Tm_c 57.38, soluble.
- R2_C06_132R>P+169M>P+2S>D — pH_opt 6.0932 (Δ = -0.2180), Tm_c 56.97, soluble.
- R2_C02_132R>P+169M>P — pH_opt 6.0953 (Δ = -0.2159), Tm_c 57.09, soluble.
- R2_C05_132R>P+169M>P+48F>D — pH_opt 6.0985 (Δ = -0.2127), Tm_c 57.10, soluble.

## Selection

The 5 candidates above are ranked by predicted pH_opt ascending, ties broken by Tm_c descending. All are soluble and exceed the pre-registered 0.10 pH-margin. Sealed as selection.csv + selection_seal.json (SHA-256 = 8f3cd4dfd5c334258d468d3ae3179986d978bf378a45edd92f65327cd3ebb861) BEFORE any external evaluation.

## Limitations

- The primary metric (pH_opt ensemble prediction) is a sequence-based proxy with no experimental validation; EpHod's published per-residue/per-enzyme uncertainty is not exposed here. The 0.10 pH-unit margin is descriptive, not a significance test.
- No candidate-specific structure predictions were run (the environment spec requires per-candidate structures; none were submitted for the final 5 candidates; see below).
- No MolProbity/Catalytic_Geometry analysis was run; catalytic geometry is parent-only from 1XNB.
- The ESM-2 scan is a sequence-plausibility ranking tool, not a pH_opt predictor; chemical intuition is exploratory only.
- No experimental activity is claimed; computational scores do not establish experimental improvement.

## Net result

Best computational candidate (R2_C07) predicts pH_opt 6.0485 vs parent 6.3112 (Δ = -0.2627 pH), with Tm_c 57.11 vs parent 57.49 (-0.38 degC) and unchanged solubility label. This is an in silico evidence claim only; experimental validation is required.

## Unresolved items

- Candidate-specific structures (Boltz2 / Protein_Structure_Prediction_agent) were not submitted in this run; structurally-guided confirmation of the final candidates remains open.
- Boltzmann billing metadata is partial (only the Round-1 status response included a billing array).
- Queue times are not exposed.
