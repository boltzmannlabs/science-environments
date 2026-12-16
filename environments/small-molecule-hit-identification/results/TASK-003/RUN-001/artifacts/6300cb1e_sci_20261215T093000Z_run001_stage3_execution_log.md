# Stage 3 — Workflow Execution Log

## Timeline (UTC, 2026-12-15)
- 08:07 — Pocket crop built from 4EIY (275 receptor atoms + 25 ZMA atoms; ligand retained).
- 08:07 — Stage 1/2 frozen before any execution.
- 08:07 — Structure_Based_Generator (50 shapes x 20 decodings, pocket crop) submitted; accepted job `6b20f586c4c4cc6581e15bda`. Status: Success (125 s); downloaded `sbg_raw.csv` (936 valid molecules).
- 08:11 — Local rdkit filtering: Tanimoto < 0.55 vs ZM-241385 → 936 (no filtering removed non-similar molecules; all pass). QED>=0.7, MW<=420, TPSA<=100, SA<=4.0 → 736; unique dedupe → 40 (after scaffold dedup 40 unique canonical smiles); diversity-screened pick (Tanimoto >= 0.45 between picks, QED sort) → 20 diverse (A2A-001..020).
- 08:13 — NESSO binding-affinity job `6b20f6b1ed483b9c53b1a129`: 84 ligand-protein pairs (20 candidates + CTRL-ZM241385 x 4 receptors); Success (488 s); downloaded `nesso_results.csv`.
- 08:23 — Property_Prediction (propinf, BBB/Solubility/Lipophilicity/hERG/AMES/DILI/Bioavailability/PPBR/PAMPA) job `6b20f8ee9ffb40915493804d`: 21 compounds; Success (70 s); downloaded `admet_results.csv`.
- 08:28 — Novelty (ChEMBL, Similarity 0.8) job `6b20fa4ab6eada7de2c91f88`: 10 Top-10 candidates; Success (58 s); downloaded `novelty_results.csv` — all 10 patentable / no similar data found.
- 08:31 — Vina_basic_docking job `6b20fadab6eada7de2c91fdc`: 11 ligands (10 candidates + CTRL-ZM241385); docking_results.csv + docking_sdf.zip downloaded; 10 candidate poses + 1 ZM-241385 pose = 11 SDFs; interaction analysis FAILS with "Incomplete receptor: 7 residues have missing heavy atoms; GLN148.A is missing OE1, NE2". The receptor is incomplete in 4EIY (missing heavy atoms for 7 residues including GLN148.A); docking scores are valid, interactions are NOT. Flagged in 04_final_results.md.
- 09:27 — Final ranking applied (on-target NESSO A2A affinity ASC with selectivity-margin tiebreak); 10 distinct scaffolds confirmed (Murcko).
- Stage 3 frozen at 09:28:25Z.

## Failures / dead-ends
1. meeko + AutoDock Vina not available in environment (venv installed, rdkit import failed in venv); Boltzmann Vina_basic_docking used instead.
2. Vina interaction analysis failed for ALL ligands (receptor missing heavy atoms: GLN148.A etc.). Docking scores are returned and used for ranking; interactions reported as unavailable.
3. Structure_Based_Generator ran 20 decodings x 50 shapes but the raw CSV contained 936 molecules; some generated SMILES are medicinal-chemistry non-standard (e.g., fused-ring naming, CF-groups) — accepted as is; synthetic feasibility is estimated by SA/QED, not by retrosynthesis.
4. Initial top-40 diversity screen used stale Morgan fingerprint call (GetMorganFingerprint with nBits); fixed via GetMorganFingerprintAsBitVect.
5. Novelty ChEMBL threshold 0.8 selected; all 10 candidates are patentable / no similar data found. ZM-241385 was also Tanimoto-checked (max ~0.20).
6. Top-10 selection: Stage 2 criterion (affinity first) applied; an alternative selectivity-first ordering is visible in the CSV (columns margin_sel).

## Boltzmann vs fallback
- Boltzmann: Structure_Based_Generator, global_binding_affinity, Property_Prediction, Novelty, Vina_basic_docking.
- Local rdkit only for: 3D/scaffold/Tanimoto/QED/SA/MW computations (already included in Boltzmann outputs but repeated locally as a sanity check).
- No other open fallbacks.
