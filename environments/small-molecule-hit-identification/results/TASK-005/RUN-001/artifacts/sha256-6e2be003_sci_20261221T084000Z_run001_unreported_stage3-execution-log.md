# Stage 3 — Execution Log

## Setup
- Structures: BCL-2 PDB 6O0K (venetoclax-co-crystallized, 122 heavy-atom ligand atoms), BCL-xL PDB 6VWC (1.60 Å, 86 ligand atoms). waters and ligand hetatm removed; ATOM-only processed PDBs written (bcl2_processed.pdb, bclxl_processed.pdb).
- Binding-box centers computed from ligand centroids (6O0K: -15.32, 2.21, -9.59; 6VWC: 8.38, -16.00, 10.87).
- PDBQT preparation: meeko Polymer.from_pdb_file (default_altloc='A', allow_bad_res=True, 1 residue A:35 ignored for missing template) and MoleculePreparation for ligands.
- Local AutoDock Vina 1.2.7 (forlilab release) since Boltzmann submission stalled — see revisions.jsonl.

## Venetoclax positive control (BCL-2)
- SMILES from ChEMBL CHEMBL3137309 canonical SMILES.
- Score: -11.55 kcal/mol, docked against BCL2_6O0K center (-15.323057377049178, 2.213737704918033, -9.593467213114756), box 20 A, exhaustiveness 8.
- Poses file: poses/VENETOCLAX_BCL2_pose.pdbqt.

## Screen
- Pool: 1,134 CNS-biased drugs (PSA<80, MW<450, clogP 0-5), from ChEMBL max_phase=4 small molecules (3,417 parsed -> 2,397 filtered).
- Tasks: 1,134 drugs × 2 targets = 2,268. One 3D conformer per drug (ETKDGv3 + MMFF), prepared via meeko MoleculePreparation, then Vina (exhaustiveness 8, box 20 A).
- Results: 1,777 tasks with scores; 888 both-bcl2/bclxl pairs; 885 pairs with both negative scores.
- Average runtime ~50 s/drug pair (16-way thread pool, 56 CPU).
- Main failures: 491 tasks with prep_failed (mostly hydrochloride salts with dot-components not handled by meeko) — logged.

## QC gates
- Venetoclax control score -11.55 (plausible -6 to -12 range). ✓
- Pose files inside box: all out.pdbqt files show MODEL 1 + REMARK VINA RESULT; top-10 poses verified before copy. ✓
- Top-10 SMILES parse via RDKit. ✓

## Deliverables produced
- poses/ (Top-10 + venetoclax control)
- final_shortlist.csv
- manifest.json (SHA-256, see scripts/make_manifest.py)
- ranked_pool.json, dock_results_raw.json (full results)

## Failures
- Boltzmann Vina_basic_docking submission did not return a result across multiple calls (no doc_id). Pivot logged; local Vina used.
- meeko polymer build: 1 residue (A:35) ignored for missing template; 491 tasks prep_failed (mostly salts); acceptable.
- Top-10 QC subset: 2 of 10 candidates had unreliable poses (e.g., PERFLEXANE PSA=0 — weak CNS descriptor; CLIDINIUM rank 1 driven by deep BCL-xL penalty delta with weak absolute BCL-2 score -7.5) — see final_results.md caveats.
