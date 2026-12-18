# Models and tools — TASK-001 / RUN-001

Execution agent: Agent Scientist (Hermes), model `glm-5.3-flash` via Boltzmann
models — owner-reported execution agent for the run (Shravaniipagare).
Runtime host: Linux (boltzmann15), conda env `akt1`, NVIDIA RTX 3060 12 GB.

## Data resources

| Resource | Use | Notes |
| --- | --- | --- |
| ChEMBL web API (`ebi.ac.uk/chembl/api/data`) | AKT1 bioactivity records and reference SMILES | 10,667 raw records for CHEMBL4282; 10,218 unique activities after dedup; 7,439 unique valid sanitized reference SMILES (2,823 actives, pChEMBL ≥ 6) |
| RCSB PDB | AKT1 protein structures | 43 AKT1 cross-referenced structures from ChEMBL xrefs; **4GV1** selected (RAC-alpha/AKT1, AZD5363-bound, 1.49 Å); 1KI6 rejected (it is HSV-1 thymidine kinase, not AKT1) |

## Software

| Tool | Version | Role |
| --- | --- | --- |
| RDKit | 2026.09.3 (conda env `akt1`; 2024.03.5 in the legacy phase) | sanitization, descriptors, QED, Murcko scaffolds, Morgan fingerprints, Tanimoto similarity |
| scikit-learn (RandomForest) | env default | activity classifier (200 trees, max_depth 12, random_state 20261215) + isotonic calibration; RF pIC50 regressor (surrogate) |
| AutoDock Vina (Python API `vina`) | env default | redocking control + 20-candidate docking; `write_pose()` used to export true docked poses |
| Meeko | 0.8.0 | ligand PDBQT preparation |
| gemmi | 0.7.5 | mmCIF handling for 4GV1 |
| GROMACS | 2025.2 (`/usr/bin/gmx`) | MD feasibility assessment only — NOT executed |
| Python stdlib + numpy/pandas/scipy | env default | pipeline glue, statistics |

## Models

| Model | Configuration | Validation |
| --- | --- | --- |
| Random Forest activity classifier | 2,823 actives + 868 negatives; 200 trees, max_depth 12, seed 20261215 | random-split CV AUC 0.9169 / AP 0.9658 / Brier 0.0884 / acc 0.8821; scaffold-split AUC 0.861 raw / 0.824 isotonic-calibrated, PR-AUC 0.950 / 0.918, acc@0.5 0.783 |
| RF pIC50 regressor (surrogate) | 3,691 pChEMBL rows; scaffold split 2,889/802 | RMSE 0.861, MAE 0.657, R² 0.541; random-split baseline unavailable (timeout) — labelled surrogate, never experimental IC₅₀ |
| Generative engine | RDKit fragment grammar: 15 two-attach cores, 5 one-attach cores, 15 linkers, 58 caps (kinase ATP-site pharmacophore fragments); atom-by-atom assembly + sanitization; seed 20261215 | 127,910 unique valid; 80,597 constraint-passing; 12,000 sampled; 5,746 Murcko scaffolds |

## Docking setup (frozen before candidate docking)

- Protein: 4GV1 (chain-prepared, AZD5363 cognate ligand 0XZ).
- Search box: center [−20.0053, 4.3438, 10.7399] (ligand mean, verified to
  < 1e-12 Å), 18×18×18 Å.
- Control: cognate redocking RMSD 0.9077 Å vs native 0XZ pose (≤ 2.0 Å gate)
  — validated **before** any candidate docking.
- Candidates: top 20 by composite score; 9/20 ≤ −8.0 kcal/mol.
- Interaction analysis: distance-cutoff residue contacts only; no invented
  H-bond angles or salt bridges.
