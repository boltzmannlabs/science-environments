# Models and tools — TASK-001 / RUN-001

Versions recorded from the execution environment (conda env `akt1`, package
metadata, read at packaging time) or from the archived run documentation; the
inventory covers the archived run. Model validation and technical checks are
reported at their recorded scope — nothing was re-executed during packaging.

Execution agent: Agent Scientist (Hermes), model `glm-5.3-flash` via Boltzmann
models — owner-reported execution agent for the run (Shravaniipagare).
Runtime host: Linux (boltzmann15), NVIDIA RTX 3060 12 GB.

| Model or tool | Version and source | License or access | Role and validation status |
| --- | --- | --- | --- |
| Agent Scientist (Hermes) with glm-5.3-flash | Execution model reported by the run owner; provider Boltzmann models. Checkpoint and request identifiers are unavailable. | Hosted model access via the owner's account; the access configuration is unrecorded. | Execution agent for the whole investigation. No standalone model validation was recorded. |
| RDKit | 2026.09.3 (conda env `akt1`; 2024.03.5 in the early legacy phase per the archived docs). [rdkit.org](https://www.rdkit.org/) | BSD-3-Clause. | Sanitization, descriptors, QED, Murcko scaffolds, Morgan fingerprints, Tanimoto similarity. Identity/dedup and frozen-constraint filtering are recorded in the archived per-molecule tables. |
| scikit-learn | 1.9.1. [scikit-learn.org](https://scikit-learn.org/) | BSD-3-Clause. | Random Forest activity classifier (200 trees, max_depth 12, random_state 20261215) with isotonic calibration, and the RF pIC50 regressor. Validation recorded in `scaffold_split_validation.json` (scaffold-split AUC 0.861 raw / 0.824 calibrated) and `pic50_regression.json` (R² 0.541); the random-split regression baseline is unavailable (timeout) and reported as such. |
| AutoDock Vina (Python API) | 1.2.7. [autodock-vina.readthedocs.io](https://autodock-vina.readthedocs.io/) | Apache-2.0. | Cognate redocking control (RMSD 0.9077 Å ≤ 2.0 Å gate, validated before candidate docking; exact value re-derived and recorded in the audit) and 20-candidate docking; `write_pose()` used for corrected pose export. Scores are approximate computations, not experimental binding energies. |
| Meeko | 0.8.0. [github.com/forlilab/Meeko](https://github.com/forlilab/Meeko) | LGPL-2.1. | Ligand PDBQT preparation. The archived preparation produced intrinsic (undocked) poses — a documented defect; corrected re-docked poses are archived and the defective originals preserved. |
| gemmi | 0.7.5. [gemmi.readthedocs.io](https://gemmi.readthedocs.io/) | MPL-2.0. | mmCIF handling for 4GV1. Ligand extraction used the prepared PDB HETATM coordinates (documented workaround); box-center verification matched to < 1e-12 Å. |
| numpy / pandas / scipy | 2.4.6 / 3.1.2 / 1.17.1 (PyPI) | BSD-3-Clause. | Pipeline glue, statistics, similarity matrices. No standalone validation recorded. |
| GROMACS | 2025.2 (`/usr/bin/gmx`). [gromacs.org](https://www.gromacs.org/) | LGPL-2.1-or-later. | MD feasibility assessment ONLY — no simulation was performed (disk limits documented); no force-field preparation was done. |
| ChEMBL web API | Accessed 2026-12-15. [ebi.ac.uk/chembl](https://www.ebi.ac.uk/chembl/) | ChEMBL data available under CC-BY-SA 3.0; API access open. | AKT1 (CHEMBL4282) bioactivity records and reference SMILES. Early-phase batch/per-molecule SMILES endpoint failures are archived (data-quality record); the re-run retrieved 7,439 unique valid reference SMILES (2,823 actives). |
| RCSB PDB | 4GV1 selected from 43 AKT1 xref structures; alternates documented in the archived audit. [rcsb.org](https://www.rcsb.org/) | PDB archive data under CC0. | Receptor and cognate ligand (0XZ / AZD5363). Structure identity verified via ChEMBL xrefs; 1KI6 rejected (HSV-1 thymidine kinase, not AKT1). |

## Models

| Model | Configuration | Validation |
| --- | --- | --- |
| Random Forest activity classifier | 2,823 actives + 868 negatives; 200 trees, max_depth 12, seed 20261215 | random-split CV AUC 0.9169 / AP 0.9658 / Brier 0.0884 / acc 0.8821; scaffold-split AUC 0.861 raw / 0.824 isotonic-calibrated, PR-AUC 0.950 / 0.918, acc@0.5 0.783; calibration overconfident in mid-range bins (recorded) |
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
