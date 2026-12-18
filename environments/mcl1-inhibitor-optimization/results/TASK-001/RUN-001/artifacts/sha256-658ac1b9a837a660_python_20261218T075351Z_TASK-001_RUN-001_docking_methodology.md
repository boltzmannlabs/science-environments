# Docking Methodology — MCL1 Additional Validation

## 1. Software and Environment

| Component | Version/Details |
|-----------|-----------------|
| AutoDock Vina | python3.12 bindings (vina) from /home/boltzmann15/.local/lib/python3.12/site-packages |
| Meeko | Molecule/PDBQT preparation (same site-packages) |
| Gemmi | Protein structure parsing and manipulation |
| RDKit | Ligand generation, property calculation |
| Python | 3.12 (user site-packages) + anaconda3 |

## 2. Protein Structure

| Field | Value |
|-------|-------|
| PDB ID | 2PQK |
| Title | Human Mcl-1 + Bim BH3 peptide |
| Resolution | 2.00 Å |
| Method | X-ray crystallography |
| Chain A | MCL1 (145 residues after stripping ZN ions, NA and waters) |
| Chain B | Bim BH3 peptide (reference, not docked) |
| Source | RCSB PDB, downloaded 2026-12-18 |

The BH3 peptide in chain B was used to define the binding-site center (centroid of non-water heavy atoms), not as a docking ligand.

## 3. Protein Preparation

1. `2PQK.cif` read with gemmi
2. Chain A (MCL1) extracted; waters (HOH), ZN ions and NA ions removed
3. Remaining 145-residue MCL1 chain written as PDB
4. Meeko `Polymer.from_pdb_string` with `allow_bad_res=True` and `default_altloc="A"`
5. Two residues (A:197, A:222) failed template matching (no LYS/ARG template in meeko default); they were ignored with a warning but the receptor was still parameterized
6. `PDBQTWriterLegacy.write_from_polymer` generated the PDBQT receptor file

## 4. Ligand Preparation

50 candidates from `boltzmann_ic50_input.csv` + MIM1 reference = 51 ligands.
For each ligand:
1. SMILES read from CSV
2. RDKit mol → `AddHs` → `EmbedMolecule` (ETKDGv3, ETKDG fallback)
3. Meeko `MoleculePreparation(charge_model='gasteiger', load_atom_params='ad4_types')` to parameterize
4. `PDBQTWriterLegacy.write_string` → PDBQT file

All 51 ligands prepared successfully (51/51 OK).

## 5. Docking Parameters

| Parameter | Value |
|-----------|-------|
| Scoring function | vina (SF) |
| Center | (12.41, 26.09, 35.11) — BH3-peptide centroid |
| Box size | 40.0 × 40.0 × 40.0 Å |
| Spacing | 0.375 Å |
| Exhaustiveness | 8 |
| N poses | 5 |
| Min RMSD | 1.0 Å |
| Max evals | 0 (heuristics) |
| All CPUs | cpu=0 |

Note: 40×40×40 Å box is larger than the recommended <27000 Å³ volume; this produces suboptimal search efficiency but does not invalidate the docking. Box is larger than the BH3-binding pocket to ensure edge-effect coverage.

## 6. Docking Execution

All 51 ligands docked sequentially, ~15–19 s per ligand. All 51 completed successfully (OK: 51, Failed: 0).

## 7. Pose Analysis

For each docked pose (first model, best score):
- H-bond detection: ligand heteroatoms (N/O) within 3.5 Å of protein N/O atoms
- Best (shortest) contact kept per ligand atom
- No force-field scoring; distances and geometry only

## 8. Docking Results Summary

| Pose | Dock score (kcal/mol) | Best MIM1 reference |
|------|----------------------|----------------------|
| MLC-0013 (idx 12) | -6.664 | MIM1: -6.219 |
| MLC-0029 (idx 28) | -6.645 | Δ vs MIM1: -0.426 |
| MLC-0050 (idx 49) | -6.575 | Δ vs MIM1: -0.356 |
| MLC-0033 (idx 32) | -6.558 | Δ vs MIM1: -0.339 |
| MLC-0007 (idx 6) | -6.416 | Δ vs MIM1: -0.197 |

13 of 50 candidates outperformed MIM1 by docking score (more negative). None reached a meaningful 0.5-kcal/mol threshold. See updated_ranking.csv for full list.
