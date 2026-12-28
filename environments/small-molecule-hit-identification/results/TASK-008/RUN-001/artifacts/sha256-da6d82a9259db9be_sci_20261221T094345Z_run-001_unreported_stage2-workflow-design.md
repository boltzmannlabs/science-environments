# Stage 2 — Workflow Design: Multi-Objective Lead Optimization (Pan-SIK)

## Pipeline
1. **Reference data**: PDB 8OKU (SIK3, HETATM VRU = known inhibitor); target sequences SIK1 P57059, SIK2 Q9H0K1, SIK3 Q9Y2K2; off-target sequences TBK1 Q9UHD2, IKKε Q14164, MARK1 Q9P0L2, AMPKα1 Q13131, ABL1 P00519, ALK5 P36897.
2. **Candidate generation** (Boltzmann, first choice):
   - `Lead_Optimization_Mcts` and `Lead_Generation_Graph_GA` on MRT67307 with global_models = {Bioavailability, Solubility, hERG, AMES, DILI, Clearance, Lipophilicity} bounded to improved-vs-lead ranges.
   - Fallback (if jobs fail or return unusable): scripted analog design with RDKit (modify amide tail, phenyl tail, core heteroatom) + local screening, logged as fallback in revisions.jsonl.
3. **Active-set evaluation** (Boltzmann with fallback):
   - `global_ic50` (pIC50/IC50) for on-target SIK1/2/3 (direct sequence mode or CSV) and key off-targets.
   - `global_binding_affinity` (NESSO score) for SIK3 8OKU-relevant target as secondary potency read.
   - `Property_Prediction` (propinf) for PK/ADMET: Bioavailability, Solubility, PAMPA/CaCo2 permeability, Half Life, Clearance, Lipophilicity, hERG, AMES, DILI, BBB, HIA. Upload one CSV of SMILES per evaluation batch.
4. **Docking / poses**: `Vina_basic_docking` for SIK3 8OKU (receptor uploaded, smiles CSV). Historical worker failures noted — accept failure, fall back to documented local docking or report poses from pipeline staging (no fabricated poses).
5. **Novelty & diversity**: RDKit fingerprints (Tanimoto) vs MRT67307 and each other; Butina clustering via Boltzmann `Butina_Clustering` optional.
6. **Ranking & shortlist**: composite score across potency/selectivity/PK-safety/novelty; Top-10 + MRT67307 control; final_shortlist.csv with all metrics, provenance, and rationales.
7. **QC gates**: (a) MRT67307 control must complete all evaluations — no claimed improvement without control; (b) every Top-10 candidate must have instrumented global_ic50 pIC50 and at least one PK metric; (c) novelty ≥ threshold vs lead; (d) no candidate may be a graph-identical duplicate of MRT67307.
8. **Outputs**: Stage 1/2 frozen; Stage 3 logs (scripts, revisions.jsonl, execution_log); Stage 4 final_shortlist.csv, poses/, manifest.json with timestamps + SHA-256.

## Tools chosen (Boltzmann first)
- Lead optimization: Lead_Optimization_Mcts (primary), Lead_Generation_Graph_GA (backup).
- Potency/selectivity: global_ic50 (primary), global_binding_affinity (secondary).
- ADMET/PK: Property_Prediction (propinf).
- Docking: Vina_basic_docking (primary), documented local pose if needed.
- Scaffold/novelty: RDKit + Butina Clustering (optional).

## Fallbacks
- If Boltzmann Lead-Optimization returns 0 usable molecules or fails, use local RDKit-driven analog generation with explicit modification-class diversity.
- If Vina_basic_docking fails (known historical instability), use documented PDB-guided local scoring only; report absence honestly.
- If Property_Prediction CSV returns unusable columns, fall back to RDKit descriptors + literature-style heuristic labels but NEVER report such as measured.

## Ranking criteria
composite_score = w_sik*rank(sik_ic50) + w_sel*rank(sik_vs_off_target_ratio) + w_pk*rank(pk_admet_safety) + w_novel*rank(novelty), weights logged; Top-10 by composite.
