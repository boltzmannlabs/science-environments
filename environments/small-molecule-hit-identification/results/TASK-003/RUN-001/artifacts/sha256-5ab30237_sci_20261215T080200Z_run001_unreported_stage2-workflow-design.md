# Stage 2 — Workflow Design

## Objective
Top-10 novel, CNS-penetrant, subtype-selective hA2AAR antagonists, de novo, from 4EIY.

## Tool selection

**Boltzmann platform tools (primary):**
- Structure_Based_Generator: de novo small-molecule generation conditioned on uploaded hA2AAR binding-pocket PDB. This is the main novelty engine.
- global_binding_affinity (NESSO): predicted binding affinity energy for each candidate vs. hA2AAR (P29274) and subtype sequences (P30542, P29275, P0DMS8). Calibration vs. ZM-241385.
- Property_Prediction (propinf): BBB, solubility, lipophilicity, CNS-relevant ADMET, tox flags for all candidates.
- Novelty: ChEMBL/SureChEMBL/Enamine identity/similarity check vs. known ligands.
- Novelty/clustering (local rdkit): Tanimoto scaffold diversity, similarity vs ZM-241385.

**Justified open fallbacks:**
- Docking: Boltzmann's Vina_basic_docking has historical worker-failure notices; if it fails, use local Open-Babel/Meeko + AutoDock Vina (or rdkit-based placement) as documented fallback. Docking is used for pose generation + qualitative interaction analysis; binding plausibility is corroborated by NESSO affinity, not docking score alone.
- 3D structure prep for docking: rdkit + meeko locally (documented fallback, Boltzmann may not ship a docking prep tool).

## Controls / QC gates
- Control: ZM-241385 (SMILES `Oc1ccc(CCNc2nc3nc(c4ccco4)nn3c(N)n2)cc1`, CAS 139180-30-6) docked in 4EIY as reference antagonist. Every candidate must beat/match the control's pose quality and NESSO affinity.
- Novelty gate: < 0.7 Tanimoto vs ZM-241385 and known A2AAR ligands; ChEMBL similarity < 0.8 or identical < threshold.
- On-target gate: NESSO predicted affinity at hA2AAR observably better than or comparable to ZM-241385.
- Selectivity gate: predicted affinity at hA2AAR better than at hA1/hA2B/hA3 (ratio >= 3x preferred).
- CNS gate: BBB model positive (or check-only with explicit caveat), TPSA < 100, MW < 450, logP < 4, no AMES/DILI/hERG flag.
- Diversity gate: Top-10 spans >= 4 scaffolds; no scaffold > 3 of top-10.

## Prioritization criteria (frozen)
Rank by: (1) Novelty pass + no tox flag; (2) on-target NESSO affinity vs control; (3) subtype selectivity margin; (4) CNS ADMET pass; (5) docking pose quality + interaction continuity; (6) diversity coverage. Ties broken by synthetic feasibility (MW, ring count, functional group simplicity).

## Stage 3 execution plan
1. Download/process 4EIY (done: PDB saved, ZM-241385 SMILES fixed).
2. Generate de novo candidates via Structure_Based_Generator (uploaded pocket PDB).
3. NESSO affinity prediction (candidates + ZM-241385 + controls) vs hA2AAR and subtypes.
4. ADMET/CNS prediction via Property_Prediction.
5. Novelty checks via Novelty tool + local rdkit.
6. Local docking of top candidates vs control; pose saving to poses/.
7. Rank, finalize, checksum.
