# TASK-011 — Atomistic Conformational Ensemble & Active-Site Preorganization Screening

Environment: Denovo-Enzyme-Design / TASK-011-denovo-placer-ensemble-preorganization
Run ID: run_20261222_130451_3a9bb4
Tool: Boltzmann `placer_agent` (PLACER, SE(3)-equivariant GNN, upstream commit 7dc5563300e7143582d85636bdd413d4c7688e9a, image 100.123.45.72/library/placer:v6)

## Inputs

| File | SHA-256 |
|---|---|
| inputs/5AN7.pdb | 30b425135ee93569276001e5a964a38b03c51a2bb93ce1da9399146893195e83 |
| inputs/5AN7.fasta | 666554a43c6d304bf2720b9ddf4fe660d9f2ef52cebfbe62c37885166ebb2415 |
| inputs/5AN7_placer.pdb (reviewed copy with distinct ligand chain B) | ba559866e369ec5ed01f8011132b3ca99e43e2faaaf6196825f00376fb897ff3 |

Parent: RA95.5-8F retro-aldolase (de novo serine hydrolase), 5AN7, monomer, E.C. 4.1.2.13.
Protected residues (fasta 1-based): Y51, K83, N110, Y180 → PDB resseq 1051, 1083, 1110, 1180.
Bound ligand: LLK, (2E)-1-(6-methoxynaphthalen-2-yl)but-2-en-1-one, PDB resseq 5001, chain B.
Modified residue: MHO A 1237 (S-oxymethionine, MODRES 5AN7).
No cofactor/metals beyond PO4 4002/4003 in chain B.

## Workflow

Two PLACER jobs were run with the same uploaded input (`users/6908525f989512db60f7be03/1797946265973/5AN7_placer.pdb`):

1. **Holo** (`predict_ligand=["LLK"]`, use_sm=true): 10 conformational samples, rerank=prmsd, suffix=holo.
   - doc_id 6b2a7ba7e9c6e73cbf3e28da; experiment "PLACER - 20261222-133025Z - 71ccce"; native runtime 28.9 s; 10/10 samples returned.
2. **Apo** (`use_sm=false`, target_res="A-1051", no predict_ligand): 10 conformational samples, rerank=prmsd, suffix=apo.
   - doc_id 6b2a7c1c4379ebf934a592a0; experiment "PLACER - 20261222-133313Z - 669a01"; native runtime 29.0 s; 10/10 samples returned.
   - billing record: total_tool_runtime=43 s, rounded to 1 minute, rate $50/h, amount 1.

Initial input (5AN7.pdb with protein and ligand both in chain A) was rejected twice with "PLACER PDB input requires separate protein and ligand chain IDs". A reviewed copy with non-water HETATM records (LLK, MHO, PO4) moved to chain B was prepared without changing coordinates; waters remain in chain A. Coordinates are unchanged from the original. The first rejected holo submission exposed the chain-ID requirement; the corrected holo submission succeeded.

## Metrics (computed locally from returned models + 5AN7_placer.pdb reference; support-only geometry, no scientific predictor)

All metrics use CA-Kabsch alignment (ref=5AN7_placer.pdb, model=PLACER model). Active-site sidechain RMSD (sc_rmsd_A) is computed over heavy atoms of residues within 10 Å of the LLK ligand centroid (32 residues; ~143/135 atoms across holo/apo). Motif RMSD (motif_rmsd_A) is computed over heavy atoms of the 4 protected residues (116 atoms).

Holo: CA RMSD 0.13–0.14 Å; motif RMSD 0.61–1.21 Å; sidechain RMSD 0.97–1.40 Å.
Apo: CA RMSD 0.09–0.11 Å; motif RMSD 0.55–1.19 Å; sidechain RMSD 1.18–1.66 Å.

Note: PLACER's native per-model `rmsd` column reports a fixed 0.0 for apo models (it does not return a coordinate-space RMSD in apo mode); motif/sc RMSD columns here are computed from PLACER model coordinates against the 5AN7 reference, not from the native CSV.

## Selection (frozen before rank choice in selection_seal.json)

Per state (holo, apo), rank ascending by sidechain RMSD (sc_rmsd_A); tie-break = higher pLDDT. Top-5 in each state are in selection.csv; all 20 candidates are listed with ranks. PLACER native pLDDT column is retained for provenance.

Top holo candidate: holo_2 (sc_rmsd 0.967 Å, motif 0.868 Å, pLDDT 0.965).
Top apo candidate: apo_2 (sc_rmsd 1.177 Å, motif 0.905 Å, pLDDT 0.985).

## Observations

- Apo sidechain RMSD (1.18–1.66 Å across the 10 apo samples) is consistently higher than holo (0.97–1.40 Å), consistent with the expected lack of ligand-induced preorganization in the apo ensemble.
- Apo native pRMSD (0.64–0.78 Å) is lower than holo native pRMSD (1.63–4.97 Å). PLACER's native pRMSD is a model-internal score, not a coordinate-space RMSD, and should not be compared directly to the coordinate-space RMSD values in observations.csv.
- Both states report high pLDDT (holo 0.51–0.97, apo 0.98–0.99). Holo model 9 (pLDDT 0.506) is an outlier on the PLACER native confidence metric despite a low coordinate-space sidechain RMSD.
- The apo run was executed with target_res=A-1051 (TYR, fasta pos 51 / PDB resseq 1051), the closest catalytic motif residue to the binding site.

## Limits and caveats

- This is a conformational-ensemble screen, not a catalysis/barrier calculation. No kcat/Km, no chemical barrier, no solubility or aggregation evidence is provided.
- PLACER native pLDDT, pRMSD, lddt and PLDDT-pde are retained as reported; they are not interpreted as absolute conformational quality.
- No mutations were applied; all candidates preserve the original 5AN7 sequence and protected residues.
- The holo run had no billing record in the status response; only the apo job's billing was reported by the platform.
- The chain-ID fix was applied by moving non-water HETATM records (including MHO) into chain B; this changes the input file (hash ba559866...) but not any coordinates or chemical identity.

## Deliverables

RUN_PLAN.json, observations.csv (20 rows, 2 states × 10 models), selection.csv (20 rows, ranked), selection_seal.json, jobs.json, usage.json, REPORT.md (this file), provenance.json (SHA-256 hashes).
