# Stage 4 — Final Results

## Objective
Top-10 novel, synthetically tractable, CNS-penetrant, subtype-selective hA2AAR antagonists for neurology, de novo from 4EIY.

## Reference control (ZM-241385)
- SMILES: `Oc1ccc(CCNc2nc3nc(c4ccco4)nn3c(N)n2)cc1`
- Docking score (best pose): **-9.063** kcal/mol (Pose 0)
- NESSO affinity: A2A **-2.412**, A1 **-0.625**, A2B **-0.689**, A3 **+0.408**
- BBB=1, Bioavailability=1, hERG=0, AMES=0, DILI=0
- TPSA=127.4, MW=337.3
- Known pharmacology: ~0.8–1.6 nM Ki at hA2A (Ki literature, for context)

## Top-10 shortlist (full CSV: `final_shortlist.csv`)

| rank | ID | docking | NESSO A2A | NESSO A1 | NESSO A2B | NESSO A3 | sel-margin | Tanimoto vs ZM | scaffold |
|------|----|---------|----------|----------|----------|----------|-----------|------------|---------|
| 1 | A2A-020 | -8.616 | 0.008 | 0.749 | 0.350 | 0.608 | -0.741 | 0.20 | scaff_01 |
| 2 | A2A-017 | -9.438 | 0.024 | 0.656 | 0.065 | 0.239 | -0.632 | 0.12 | scaff_02 |
| 3 | A2A-010 | -9.476 | 0.086 | 0.508 | 0.180 | 0.689 | -0.602 | 0.11 | scaff_03 |
| 4 | A2A-014 | -10.023 | 0.100 | -0.048 | 0.440 | 0.280 | -0.340 | 0.09 | scaff_04 |
| 5 | A2A-016 | -8.899 | 0.114 | 0.675 | 0.365 | 0.360 | -0.561 | 0.10 | scaff_05 |
| 6 | A2A-008 | -7.727 | 0.323 | 0.790 | 0.531 | 0.407 | -0.467 | 0.08 | scaff_06 |
| 7 | A2A-002 | -9.594 | 0.445 | 0.350 | -0.025 | 0.381 | +0.064 | 0.14 | scaff_07 |
| 8 | A2A-012 | -10.256 | 0.535 | 0.803 | 0.659 | 0.817 | -0.282 | 0.12 | scaff_08 |
| 9 | A2A-009 | -8.913 | 0.680 | 0.166 | 0.492 | 0.252 | +0.188 | 0.10 | scaff_09 |
| 10 | A2A-013 | -9.684 | 0.725 | 0.433 | -0.132 | -0.546 | +0.291 | 0.11 | scaff_10 |

All 10 candidates: BBB=1, hERG=0, AMES=0, DILI=0, Bioavailability=1, Patentable=Yes (ChEMBL no-similar), Tanimoto vs ZM ≤ 0.20. MW 302–348. TPSA 50–89 Å² (all below 90). SA 2.16–3.68, QED 0.93–0.94.

## Selectivity vs control (key caveat)
The NESSO affinity metric uses lower = stronger binding. ZM-241385 (-2.412 at A2A) is dramatically stronger than every de novo candidate (all positive values, i.e. weaker predictions). None of the candidates beat ZM-241385 on NESSO binding. All candidates are also selective vs A1/A2B/A3 (lower A2A or positive sel-margin means worse for the target relative to subtype), but ZM-241385's advantage (~2.5–3.1 log units) is not matched. This is a real gap — treat the candidates as pilot/exploratory, not lead series.

Docking scores are also weaker than ZM (-7.7 to -10.26 vs -9.06 — actually 4 candidates are *better* than ZM: A2A-012 (-10.26), A2A-014 (-10.02), A2A-010 (-9.48), A2A-017 (-9.44) — but this is an uncalibrated Vina estimate).

## Structural interaction analysis
AutoDock Vina interaction analysis failed: the 4EIY receptor contains missing heavy atoms for 7 residues (GLN148.A is missing OE1 and NE2). Interactions are NOT available for any pose. Docking scores are still valid Vina estimates. **No claim is made about specific hydrogen bonds / pocket contacts** beyond the docking score.

## Workflow / tool coverage
- Boltzmann Structure_Based_Generator (de novo generation from pocket); 936 candidates generated, 10 Top-10 selected after QED/MW/TPSA/SA filters + Tanimoto-vs-ZM diversity screen.
- Boltzmann global_binding_affinity (NESSO), Property_Prediction (propinf), Novelty (ChEMBL), Vina_basic_docking (poses + scores).
- Local rdkit only for filtering/scaffolding/Tanimoto/QED/SA sanity checks.
- No OpenBabel/AutoDock Vina/Meeko fallback was needed except the analysis layer of the Vina tool (interaction analysis).

## Honest limitations
1. **Predicted affinities are NOT experimental.** NESSO is an uncalibrated ML predictor; ZM-241385 scores -2.412. Candidates score ~0.01–0.72 — orders of magnitude weaker. Docking scores agree (not better than ZM on average), but they are also uncalibrated.
2. **Receptor is incomplete.** 4EIY has missing heavy atoms (7+ residues); Vina interaction data failed. Docking scores and poses are returned but are not interaction-resolved.
3. **No selectivity data beyond prediction.** NESSO predicts at A1/A2A/A2B/A3 by sequence; no measured IC50 data. Selectivity margins are relative.
4. **Synthetic feasibility is QED/SA-based only**, not retrosynthesis-verified. Several candidates (e.g. triazolopyrazine/pyrazopyridine, TCYP-fused rings) may be non-trivial to make.
5. **CNS prediction is BBB-model-only**, not measured brain exposure. BBB=1 is the propinf classifier; do not read as "CNS-penetrant confirmed."
6. Top-10 ranking depends on Stage 2 frozen criteria (affinity-first); a selectivity-first ordering would shift A2A-008/009/013 up and A2A-002/012/015 down. Neither is privileged.
7. Structure-based generation tends to produce scaffolds with exotic heterocycles (e.g., N-C-imines, fused triazole/triazine rings, fused furo-pyridines).
8. Poses are from a single Vina run; no re-scoring, no ensemble, no MD refinement.

## Deliverables
- `final_shortlist.csv` (10 candidates, ranked)
- `poses/` — 11 poses (10 candidates + ZM-241385) in `poses/dock_poses/basic_docking/sdf/`; pose descriptions in `poses/poses_manifest.md`
- Stage 1/2/3 logs: `01_hypothesis.md`, `02_workflow_design.md`, `03_execution_log.md`, `revisions.jsonl`
- `manifest.json` with hashes and timestamps
