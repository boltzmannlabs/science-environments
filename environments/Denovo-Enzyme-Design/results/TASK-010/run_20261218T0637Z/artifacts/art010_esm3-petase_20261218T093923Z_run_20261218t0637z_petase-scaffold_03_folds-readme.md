# 03_folds

AlphaFold2/ColabFold structures were computed via boltzmann Protein_Structure_Prediction_agent (job 6b24e41e20378d030f19ee83, experiment "AlphaFold Monomer (ColabFold) - 20261218-074323Z - 281bc1").

The summary CSV lists the per-candidate PDBs but the native boltzmann download tool only exposes the CSV. Full PDBs were not directly downloadable (only CSV artifact was exposed). Per-candidate pLDDT and pTM are in `../observations.csv` and `../selection.csv`.

Input sequences used for folding: `../02_sequences/all_candidates.fa`

For a full AlphaFold re-fold, resubmit the four accepted sequences via Protein_Structure_Prediction_agent with output_folder set to this directory.
