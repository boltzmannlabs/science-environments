# Model Selection and Configuration — Independent AKT1 De Novo Discovery

**Date:** 2026-12-15

## Generation model

- Engine: RDKit (2024.03.5 in legacy profile; 2026.09.3 in current conda env).
  Atom-by-atom dummy-atom graph surgery.
- Fragments: 15 two-attach cores (purine, indole, oxindole, quinazoline,
  pyrimidine, pyridine, triazole, piperazine, piperidine, pyranone,
  benzothiophene-like, urea/amide/ether/sulfone, phenyl core),
  5 one-attach cores, 15 linkers, 58 caps.
- Seed: 20261215.
- Enumeration: every (core, linker, capA) × capB combination enumerated for
  two-attach cores (A/B/E routes) plus one-attach routes (C/D).
- Assembly: atomic join; sanitize with Chem.SanitizeMol; dedup by
  MolToSmiles; constraints filter applied last.
- Final sampling: random.sample(kept, 12000, seed=20261215).

## Reference data

- ChEMBL activities (CHEMBL4282): 10,667 records; SMILES reference set
  inaccessible (see data_quality_report.md).
- PDB 1KI6 (human AKT1 + ligand) — no docking engine present.

## Target-activity model

NOT TRAINED. ChEMBL reference SMILES were not retrievable; classification
is not possible honestly. target_activity_predictions.csv reports NaN
probabilities and a clear not-trained status. No predicted pIC₅₀ is claimed.

## Docking/interaction model

NOT RUN. No docking engine (AutoDock Vina, GOLD, Glide, etc.) is available
in the environment. Cognate redocking control NOT RUN. See
target_interaction_results.csv (empty placeholder with explanation).

## Software versions

- Python 3.12.2 (generation) / 3.14.9 (analysis)
- RDKit 2024.03.5 (generation) / 2026.09.3 (analysis)
- NumPy/Pandas/SciPy/scikit-learn on the current environment.
