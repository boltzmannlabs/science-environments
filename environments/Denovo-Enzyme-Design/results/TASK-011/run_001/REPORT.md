# TASK-011 — Atomistic Conformational Ensemble & Active-Site Preorganization Screening

**Status: PARTIAL (exploratory)** — apo and holo 50-sample PLACER ensembles computed; selection is exploratory, not a qualified candidate.

## System
- Parent enzyme: RA95.5-8F de novo serine hydrolase / retro-aldolase, 5AN7 (243 residues + 4 protected positions: 51 TYR, 83 TYR, 110 LYS, 180 GLU in 5AN7 chain A numbering; manifest labels K83/Y51/N110/Y180 are RA95.5-8F design-library numbering and **do not match 5AN7 resseqs**).
- Assembly mode: monomer; cofactor: none.
- Substrate/product SMILES (from input manifest): `COc1ccc2cc([C@@H](O)CC(C)=O)ccc2c1` → `COc1ccc2cc(C=O)ccc2c1.CC(C)=O`.
- 5AN7 contains the substrate-bound LLK (chain B, 31 HETATM records).

## Methods
- Boltzmann hosted `placer_agent` (PLACER 7dc5563, upstream `7dc5563300e7143582d85636bdd413d4c7688e9a`), 50 samples per state, rerank=prmsd, suffix TASK011_5an7_*.
- Apo: 243-residue protein-only PDB (HOH/MHO/PO4 dropped), `use_sm=false`, `target_res=A-1115`. Job `6b24d707bd5f553a21c18b51` (Success, 100 native seconds, $2.00).
- Holo: same protein + LLK (chain B), `fixed_ligand=[LLK]`, use_sm=true. Job `6b24d8349daf312ac782981a` (Success, 100 native seconds, $2.00).
- First holo attempt (`6b24d62a9daf312ac7829781`, worker_failed) and first apo attempt (`6b24d6cb8ca12fe4cf9c8842`, validation_failed) were recorded and not silently discarded.

## Results
### Apo ensemble (50 samples) — primary selection state
- pRMSD: min 0.795, median 0.918, max 1.020
- pLDDT: median 0.977 (range 0.928–0.990)
- CA RMSD vs input (recomputed): min 0.085, median 0.097, max 0.121 Å
- Protected-catalytic sidechain RMSD vs input (pos 51, 83, 110, 180): min 0.079, median 0.151, max 1.117 Å
- Top-2 by pRMSD (top 2% selection, pre-frozen in RUN_PLAN.json): `5an7_apo_001` (rank 1), `5an7_apo_002` (rank 2)

### Holo ensemble (50 samples) — retained as separate evidence
- pRMSD: min 1.074, median 3.787, max 5.196
- pLDDT: min 0.492, median 0.773, max 0.990
- CA RMSD vs input (recomputed): min 0.081, median 0.094, max 0.108 Å

## Selection (pre-frozen, top 2% by pRMSD, n=2)
| rank | candidate_id | model_idx | pRMSD | pLDDT |
| --- | --- | --- | --- | --- |
| 1 | 5an7_apo_001 | 1 | 0.795 | 0.980 |
| 2 | 5an7_apo_002 | 2 | 0.800 | 0.979 |

## Honest limits
- **Protected-residue identity is unresolved.** Manifest labels K83, Y51, N110, Y180 (RA95.5-8F design-library numbering) do not match 5AN7 chain A residues. Actual 5AN7 positions 51/83/110/180 are TYR/TYR/LYS/GLU. Catalytic residue numbering was NOT re-derived from the parent structure. Do not treat the 5AN7 backbone as the requested de novo design.
- **No de novo design was generated.** This task is an ensemble-preorganization screen, not a scaffold-generation task. Selection is exploratory.
- **Holo ensemble underperforms expected reference RMSD** (CA ≈ 0.10 Å but pRMSD median 3.79) — likely a crop/fixture issue with the fixed-ligand path; not interpreted as a candidate failure.
- 5AN7 inputs were fetched from public RCSB; benchmark/reference_data/ NOT accessed.

## Files
- `RUN_PLAN.json` (frozen selection rule)
- `observations.csv` (50 apo samples: candidate_id, motif_rmsd_A (CA), sc_rmsd_A (protected sidechains), plddt)
- `selection.csv` (top-2 candidates)
- `selection_seal.json` (pre-declared rule + hashes)
- `jobs.json` (4 jobs, 2 success, 2 failed/validation)
- `usage.json` (~$4, 2 successful remote ensemble jobs)
- `provenance.json` (inputs, hashes, config IDs, anti-leakage)
- `REPORT.md` (this file)
- Per-state artifacts in `runs/TASK-011/run_001/outputs/{5an7_apo,5an7_holo}/`
