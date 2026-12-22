# Stage 2 — Workflow Design: Dual SYK + HDAC6 Lead Optimization

Date: 2026-12-16 (frozen before Stage 3 experiments)
Starting lead: Entospletinib
On-target structures: 4PUZ (SYK kinase), 5EDU (HDAC6-CD2)

## Overall workflow

1. **Data acquisition & QC**
   - Fetch 4PUZ.pdb and 5EDU.pdb from RCSB (done in Stage 3).
   - Validate each structure, extract ligand centroid and pocket residues.
   - Prepare processed receptor PDBs (water/ions kept minimal) with a clean binding-box centre and radius for each target.
2. **Candidate generation (structure-guided)**
   - Hand-design ~30-40 analogs from the Entospletinib core with distinct modification classes:
     - C1: para-aniline lipophilic extension (phenyl, cyanophenyl, trifluoromethylphenyl)
     - C2: para-aniline heteroaryl/polar extension (pyridyl, imidazolyl, oxadiazolyl)
     - C3: amine-cap / basic-center-of-gravity modulation (replace tetrahydropyrrole with morpholine/piperidine/aminopyridine)
     - C4: pyridyl-ring heteroatom tuning (N-methoxy, N-oxalyl, 5-position substitution)
     - C5: linker-to-HDAC-pharmacophore extension (hydroxamate-free: amide, ether-oxazole, phenolic ether → polar HDAC-binding tail)
   - Keep ≥10 candidates per class; total ≥ 50.
3. **Primary docking (Boltzmann Molecular Docking, Vina basic)**
   - Upload receptor PDB and ligand CSV (`SMILES,NAMES`) to Boltzmann.
   - Dock all candidates against 4PUZ (SYK) and 5EDU (HDAC6).
   - Record scores; gate: any candidate with docking score worse than Entospletinib baseline is rejected unless uniquely useful.
4. **Off-target / selectivity proxy**
   - For the Top-20 candidates, compute simpler structure-guided descriptors (LogP, TPSA, H-bond donor/acceptor, ring system count) and dock/score against a common proxy — because full off-target HDAC crystals are not available, build a "selectivity proxy" panel: docking score at HDAC6 + descriptor-based off-target risk (Class IIa-vs-I gap). Alternative fallback: local docking with a hand-built reference grid.
5. **ADMET / safety (Boltzmann Property_Prediction)**
   - Submit Top-30 candidates in one CSV (propinf) with global_models: CaCo2 permeability, Lipophilicity, Solubility, PAMPA, hERG, AMES, DILI, ClinTox, Bioavailability, HIA, Cyp3a4 inh, BBB.
6. **Final selection**
   - Multi-objective ranking: composite score = weighted sum of (SYK vina, HDAC6 vina, off-target proxy, ADMET safety, novelty).
   - Select Top-10; generate 3D SDF poses for each via the Boltzmann Molecular Docking SDF output, or fall back to local RDKit 3D embedding with a simple conformational search to build `poses/` (if Boltzmann SDF is unavailable).

## Chosen tools and fallbacks

- Primary: Boltzmann `Vina_basic_docking` (both targets), Boltzmann `Property_Prediction` (ADMET), Boltzmann `Novelty` / `Similarity_Screening` (novelty).
- Fallback (justified): local RDKit for descriptor/ADMET baseline; local 3D embedding (ETKDG) and pose saving if Boltzmann SDF output is unavailable.
- Docking box: SYK (center from 4PUZ ligand centroid, ~20 Å radius), HDAC6 (center from 5EDU ligand centroid, ~20 Å radius).
- Engine: AutoDock Vina (via Boltzmann). exhaustiveness=8 (fast).

## Controls / QC gates
- **SYK control:** Entospletinib docked at the same box as a known-active reference; record vina score. A candidate that docks worse (by >0.5 kcal/mol) than Entospletinib at SYK is deprioritized but not hard-rejected (offsets possible by HDAC6/ADMET gains).
- **HDAC6 control:** Trichostatin A (5EDU ligand, TSN) docked as a positive control (expected to score strongly). Also dock Entospletinib itself at HDAC6 box — if it shows weak/no pose, the dual-inhibitor gain is unambiguous and the candidate is flagged "HDAC6 gain".
- **ADMET QC:** Entospletinib baseline properties (LogP, TPSA, MW) reported; gate on MW≤500, LogP≤5, TPSA≤140, no PAINS/reactive groups.
- **Novelty gate:** no candidate is an identical copy of Entospletinib or a known published dual SYK-HDAC kinase/HDAC inhibitor (e.g., a known hydroxamate dual inhibitor). Novelty vs Entospletinib Tanimoto ≥ 0.5 (i.e., ≥50% dissimilarity).

## Multi-objective prioritization criteria
Composite score (higher = better), all components normalized:

- `SYK_score`: normalized vina score vs Entospletinib baseline (more negative = better).
- `HDAC6_score`: normalized vina score vs Trichostatin A baseline (more negative = better).
- `selectivity_score`: proxy — HDAC6 vina vs naive off-target descriptor gap (more negative gap = better).
- `admet_score`: number of ADMET passes minus safety hits (AMES, DILI, hERG, PAINS).
- `novelty_score`: Tanimoto distance from Entospletinib (0.5–1.0 range, higher = more novel).
- `feasibility_score`: SA-score / synthetic-accessibility proxy (fewer rings, more standard moieties).

Rank by weighted sum; weights: SYK 0.30, HDAC6 0.30, selectivity 0.15, ADMET 0.15, novelty 0.05, feasibility 0.05. Hard gate: MW ≤ 500, no PAINS/reactive group, AMES/DILI/hERG clean.

## Stage 3 deliverables
- `03_execution_log.md` with all tool calls, scores, QC, and failures.
- `revisions.jsonl` with every mid-run pivot.
- `poses/` containing Top-10 3D complexes for both targets and controls.
- `final_shortlist.csv`, `04_final_results.md`, `manifest.json` with SHA-256 checksums.
