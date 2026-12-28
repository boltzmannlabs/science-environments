# Stage 2 — Workflow Design

## Pipeline
1. Enumerate de novo candidate scaffolds (10–20) dissimilar to harmine: piperazines, thiazoles, pyridopyrimidines, indoles (non-β-carboline), amides/heterocycles, etc.
2. For each, compute in-silico ADMET/CNS properties locally (rdkit): MW, cLogP, TPSA, HBD/HBA, rotB, Fsp3, PAINS via simple alerts, ring count, synthetic feasibility heuristic.
3. Dock Top candidates into 4YLL (DYRK1A) via Boltzmann `Vina_basic_docking` (primary) — upload 4YLL.pdb + CSV of SMILES/NAMES.
4. Calibrate against Harmine and the co-crystallized inhibitor (4E3 ligand) using Vina_basic_docking on Harmine (control) and report docking scores / poses in 4YLL.
5. Predict affinity on DYRK1A / MAO-A / CLK1 / DYRK1B via Boltzmann `global_binding_affinity` (direct SMILES+sequence) where feasible, else report caution.
6. Rank Top-10 by composite score; write CSV + manifest with SHA-256.

## Tools chosen
Primary: Boltzmann (`Vina_basic_docking`, `global_binding_affinity`, `Property_Prediction`/`QSPR_Screening` where applicable). Fallbacks: local rdkit for physchem; local vina-style scoring via AutoDock if Vina job fails. Rationale: the Boltzmann tools are authorized and preferred; fallback rationale documented here.

## QC gates
- Stage 1 freeze + 01/02 written before Stage 3 (done; revisions.jsonl will be maintained during run).
- Every SMILES validated by rdkit; un-parseable dropped.
- Docking: Harmine control score recorded; candidates that cannot be docked are marked and excluded from Top-10.
- Novelty: pairwise Tanimoto ≤ 0.6 among candidates and vs Harmine.
- Final shortlist verified to have all 4 stages' artifacts.

## Ranking formula (composite)
score = 0.45*(-docking_score_kcal) + 0.25*(-predicted_affinity_kcal or scaled score) + 0.15*(safety_proxy) + 0.10*(cns_proxy) + 0.05*(synthetic_proxy) - penalties (PAINS = -inf).

All docking scores converted to consistent sign (more negative = better).

## Outputs
- final_shortlist.csv
- poses/ (Top-10 + Harmine) 4YLL pose summaries
- manifest.json with timestamps + SHA-256
