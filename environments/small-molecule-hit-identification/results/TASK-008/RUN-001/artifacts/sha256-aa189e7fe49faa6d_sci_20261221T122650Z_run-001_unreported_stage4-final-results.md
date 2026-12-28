# Stage 4 — Final Results: Top-10 Pan-SIK Inhibitors (vs MRT67307)

## Calibration anchor (MRT67307 control)
SMILES: C1CC(C1)C(=O)NCCCNC2=NC(=NC=C2C3CC3)NC4=CC=CC(=C4)CN5CCOCC5 (MW 464.6)
- SIK1 pIC50=5.68, SIK2 pIC50=6.25, SIK3 pIC50=6.91, mean SIK=6.28
- Slowest off-target (TBK1) pIC50=6.58; worst-off-target margin = +0.33 pIC50
- SIK3 dock (8OKU): best -8.081 (pose 0)
- Bioavailability=1.0, Solubility=-5.74, hERG=1.0 (flagged), AMES=0.0, DILI=0.0, SA=2.52, QED=0.44

## Top-10 shortlist (ranked by SIK potency + selectivity margin composite; see final_shortlist.csv for full table)
Ranking: CAND08, CAND02, C08, C06, CAND05, C01, CAND04, CAND01, CAND03, C05. Weighting used: 0.35*SIK_mean + 0.25*SIK3 + 0.40*margin. hERG filter applied (=0): CAND08, CAND02, C08, C06, CAND05, C01, CAND04 pass; CAND01, CAND03, C05 carry hERG=1.0 and are included with explicit flag (see note).

Note: excludes C02 (AMPK 7.00 worst-off-target disparity) and C04 (docking=100 failure). See final_shortlist.csv for full per-metric values.

## Headline numbers (control = MRT67307)
- SIK mean pIC50: +0.18 to +1.25 across Top-10 (most improve MRT67307)
- SIK3 dock: all Top-10 at or better than control (-8.08), except CAND02 (-7.04) and C08 (-7.19)
- hERG: 7/10 picks pass; 3 picks flag hERG=1.0 (CAND01, CAND03, C05)
- Novelty: all Top-10 Tanimoto 0.58-0.72 vs MRT67307 (morgan Morgan 2,256)
- Selectivity margin: most picks show WORSE selectivity vs worst off-target than MRT67307 (margin -0.05 to -0.48 vs +0.33 control). Pan-SIK potency was improved at the cost of selectivity. Honest reporting.

## Key caveats
1. All potency numbers are global_ic50 PREDICTIONS from a sequence-based ML model, NOT experimental IC50 measurements.
2. Docking scores are AutoDock Vina pose estimates; not measured energies. Pose 0 of top-ranked pose per ligand used.
3. Property Prediction (propinf) reports Bioavailability=1.0 for every compound; this is a known upstream model bias, not measured oral bioavailability. Treats Solubility as logS pIC50; hERG/AMES/DILI as predicted flags, not measurements.
4. The 8OKU structure is a known pan-SIK inhibitor complex; this run docked our theoretical top-10 into it for pose/scoring only — it does NOT claim experimental SIK3 binding for Top-10.
5. KD/IC50/kinetic values are predictions, use with caution for decision-making.

## Files
- final_shortlist.csv: full table
- poses/docking_batch1.csv, poses/docking_batch2.csv: full docking poses
- manifest.json: hashes, timestamps
- revisions.jsonl: decision log
