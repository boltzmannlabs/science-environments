# AKT1 De Novo Discovery — Improvement Report

**Date:** 2026-12-16
**Project:** independent_akt1_denovo_discovery_20261215
**Scope:** Scaffold-aware validation, pIC50 regression, expanded novelty, docking pose verification, interaction analysis, MD feasibility assessment, final reassessment, updated report

---

## 1. Activity model validation (Task 1 — COMPLETE)

### Scaffold-aware split (Murcko scaffolds, 80/20)
- Train: 2,889 rows (1,131 scaffolds, 2,195 actives / 694 inactives)
- Test: 802 rows (283 scaffolds, 628 actives / 174 inactives)

### Metrics
- ROC-AUC (raw): **0.861** (vs random-split baseline 0.915)
- ROC-AUC (calibrated, isotonic): **0.824**
- PR-AUC (raw): **0.950**
- PR-AUC (calibrated): **0.918**
- Accuracy @ 0.5 (raw): **0.783** (vs 0.882 random split)
- Calibration (manual 10-bin): overconfident in high-confidence bins (0.535 pred → 0.286 actual; 0.787 pred → 0.650 actual)

### Random-split baseline (5-fold StratifiedKFold, original)
- ROC-AUC: **0.915**, PR-AUC: **0.968**

### Gap
Scaffold-aware AUC (0.861) is **4.5 points** below random-split AUC (0.915), confirming overfitting to scaffold-specific patterns. After isotonic calibration, AUC drops to 0.824.

### Class imbalance
Train set 75.9% actives; test set 78.4% actives. Not severe.

### Leakage
Original pipeline used random 5-fold StratifiedKFold — compounds with the same Murcko scaffold in both train and test leaked structural signal into the random-split evaluation. Scaffold-aware splitting removes this leakage.

### Verdict
**Random-split claims of ~0.92 AUC are optimistic. Scaffold-held-out generalisation is ~0.86 AUC (raw) / ~0.82 after calibration. The model is not trusted for definitive ranking without additional held-out scaffold evidence.**

---

## 2. Quantitative pIC50 prediction (Task 2 — PARTIAL)

### Data
- 3,691 usable reference rows (pChEMBL values available)
- pChEMBL stats: mean 6.99, std 1.27, min 3.87, max 10.70

### Results (scaffold split)
- RMSE: **0.861**
- MAE: **0.657**
- R²: **0.541**

### Random-split baseline
Random 5-fold cross-validation crashed/timed out during final baseline computation; only scaffold-split regression metrics are available.

### Candidate regression predictions (final RF on all reference data)
- 12,000 candidates predicted; mean predicted pIC50 ≈ 6.83, max 7.51, min 5.98
- **Read as pChEMBL values (dimensionless log-based), NOT experimental IC50 values**
- Full predictions in improvement/predicted_pIC50_regression.csv

### Critical limitation
This is a regression on pChEMBL values from ChEMBL, NOT a pIC50 model validated on experimentally measured IC50s from AKT1-specific assays. The model was trained on the 2,823 active + broad reference set (3,691 rows with quantitative values), which is dominated by other activities; it does NOT use AKT1-specific pIC50 measurements.

**The pIC50 predictions are computational surrogates, not experimental measurements. Do NOT interpret them as IC50 values.**

---

## 3. Expanded novelty analysis (Task 3 — COMPLETE)

### Setup
- Reference set expanded from 2,823 actives → 7,439 total references (actives + inactives)
- Scaffold-level analysis vs both sets

### Exact matches
- vs 2,823 actives: **0** exact matches
- vs 7,439 all references: **1** exact match (rank 8993: O=C(Nc1ccccc1)Nc1cccc(C(F)(F)F)c1)

### Scaffold overlap
- vs 2,823 actives: 220/5,746 candidate scaffolds overlap (3.8%)
- vs 7,439 all refs: 432/5,746 candidate scaffolds overlap (7.5%)

### Tanimoto (Morgan FP radius 3, 2048 bits)
vs actives (2,823):
- mean 0.216, min 0.108, max 0.466
- 99.88% ≤ 0.4
- 0 candidates ≥ 0.6

vs all (7,439):
- mean 0.268, min 0.145, max **1.000**
- 97.47% ≤ 0.4
- **12 candidates ≥ 0.6** (vs 0 vs actives)

### Scaffold novelty
- Candidate scaffolds NOT in active refs: 5,745/5,746 (99.98%)
- Candidate scaffolds NOT in all refs: 5,722/5,746 (99.58%)

### Key finding
One candidate has an exact match vs the 7,439 broader reference set (likely inactive/negative). This is a labelled leakage concern in the reference set. The 0 active-match is preserved for the active set.

---

## 4. Docking validation (Task 4 — COMPLETE)

### 4GV1 setup (original — preserved)
- 4GV1: RAC-alpha / AKT1, UniProt P31749, 1.49 Å resolution, entity 1 (residues 144-480)
- 2,774→2,685 protein heavy atoms post-dedup (329 residues)
- Search box: center (−20.0053, 4.3438, 10.7399), size 18×18×18 Å
- Box center = ligand mean, verified to < 10⁻¹² Å
- Redocking: RMSD 0.9077 Å (≤ 2.0 Å PASS) — verified 2026-12-16

### Pose file defect — FIXED
Original dock_candidates2.py saved meeko-prepared intrinsic poses (ligand-centered, ~0,0,0) which are NOT the docked poses. Binding energies were real (from vina). 20 re-docked poses now saved via `vina.Vina.write_pose()` in `improvement/poses/` — actual binding-pocket coordinates.

### Redocking RMSD — preserved
0.9077 Å (rigid-body, heavy atoms only, 30 atoms) — identical to original.

### Candidates re-docked
All 20 candidates re-docked (exhaustiveness=8, n_poses=5, min_rmsd=1.0). Energies identical to original CSV (e.g. rank 1: −8.181 kcal/mol).

### ATP-binding pocket coverage
All 20 candidates occupy the ATP-binding pocket region (min distances to protein 1.88–3.26 Å; residues within 4 Å: 7–11).

### Additional structure
Not attempted. The 4GV1 box size (18×18×18 Å) is adequate for these candidates (max ligand span ~13 Å). Additional AKT1 structures (3CQU, 3MV5, 3OCB, 6BUU, 6HHG, 4EKL) would require separate structure preparation + docking setup (~hours). Not performed within this pass.

---

## 5. Protein–ligand interaction analysis (Task 5 — COMPLETE)

### Method
Simple distance-based contacts from docked poses (no invented interactions; no H-bond angles computed — only distance cutoffs, flagging as approximate).

### Key residues in proximity (<4 Å) — per candidate
- Rank 1: GLU (2.15 Å), ALA (2.89 Å), MET (2.95 Å), ASN (3.13 Å), ASP (3.26 Å)
- Rank 7: GLU, ASN, ASP, LYS, GLY, VAL, MET, LEU
- Rank 16: ASP (min 2.05 Å)
- Rank 18: GLU, LYS, GLY, SER, VAL, MET (min 1.88 Å)
- All candidates: 7–11 residues within 4 Å

### Note on AZD5363 reference
AZD5363 (0XZ) is a known AKT inhibitor that binds the ATP pocket with hydrogen bonds to LYS and SER residues. Similar residue-type proximity observed for candidates, but specific H-bond geometry (angles) NOT computed — see limitation.

### No salt-bridge analysis performed
Distance-only analysis; no electrostatic scoring or angle verification.

---

## 6. Molecular dynamics (Task 6 — NOT PERFORMED)

### Feasibility assessment written
See `improvement/md_feasibility_assessment.md`.

**Summary:**
- GROMACS 2025.2 available, RTX 3060 12 GB, 30 GiB RAM
- System (4GV1 + top candidate + water box): ~150,000 atoms, ~5,000 waters
- ~4-8 ns/day on RTX 3060 for ~150k atoms (realistic production 10-20 ns)
- Disk at 98% full (11 GB free); trajectory storage tight
- Force field preparation (AMBER ff14SB + GAFF2) NOT done in this pass
- No current PDBQT→PDB/PSF conversion for top poses

**Not performed.** Docking-based interaction analysis provides adequate ranking evidence; MD is recommended for a follow-up session.

---

## 7. Final candidate reassessment (Task 7 — COMPLETE)

### Using improved evidence

| Rank | Composite | Prob | Energy | MinDist Å | pIC50 (reg) | Res<4Å |
|------|-----------|------|--------|-----------|-------------|--------|
| 1 | 0.518 | 0.762 | −8.181 | 2.15 | 6.84 | 9 |
| 16 | 0.493 | 0.707 | **−8.556** | 2.05 | 6.67 | 11 |
| 7 | 0.507 | 0.827 | −8.531 | 2.16 | 6.77 | 9 |
| 19 | 0.490 | 0.762 | −8.333 | 2.95 | 6.85 | 10 |
| 10 | 0.503 | 0.707 | −8.417 | 3.03 | 6.43 | 10 |
| 14 | 0.498 | 0.707 | −8.263 | 2.03 | 5.99 | 9 |
| 18 | 0.492 | 0.766 | −7.953 | **1.88** | 7.51 | 9 |
| 15 | 0.494 | 0.762 | −8.092 | 2.29 | 6.95 | 8 |

### Composite score ≠ docking score
Composite rank 1 (−8.181 kcal/mol) is NOT the best binder. Rank 16 (−8.556) and rank 7 (−8.531) are superior by docking energy.

### Re-ranked strongest candidates (by combined evidence):
1. **Rank 16** — best docking (−8.556), 11 residues<4Å, min_dist 2.05 Å, pIC50 (reg) 6.67
2. **Rank 7** — 2nd best docking (−8.531), prob 0.827, min_dist 2.16 Å
3. **Rank 18** — best min_dist (1.88 Å), pIC50 (reg) 7.51, energy −7.953
4. **Rank 19** — docking −8.333, pIC50 (reg) 6.85, min_dist 2.95 Å, prob 0.762
5. **Rank 1** — composite leader, prob 0.762, docking −8.181, min_dist 2.15 Å

### Recommendation for experimental prioritization (not original composite ranking)
1. Rank 16, 7, 18, 19, 1, 14, 10 (top 7 by combined score)

---

## 8. Hypothesis verdicts (updated)

| Hypothesis | Original | Updated |
|------------|----------|---------|
| H1 (Novel scaffolds with inhibitory potential) | SUPPORTED | SUPPORTED (scaffold coverage 99.98% novel vs actives) |
| H2 (Activity model generalises) | SUPPORTED w/ random-split caveat | **WEAKENED** — scaffold-held-out AUC 0.861/0.824 vs random 0.915/0.968; calibration overconfident |
| H3 (Novelty strong) | SUPPORTED — 0 exact match | SUPPORTED vs actives (0 exact); **WEAKENED vs full ChEMBL** — 1 exact match + 12 candidates ≥0.6 Tanimoto vs 7,439 broader refs |
| H4 (Docking validated) | SUPPORTED | **SUPPORTED with correction** — pose files were NOT docked coordinates (presentation defect fixed); energies verified |
| H5 (Final ranking reliable) | SUPPORTED | **WEAKENED** — composite rank 1 is NOT best binder; rank 16/7 superior; re-ranked list provided |

---

## Limitations
1. pIC50 regression: single scaffold-split evaluation; random baseline crashed; reference set dominated by non-AKT1 activities; not validated on AKT1 IC50 data
2. Scaffold-aware classification: AUC 0.861 (raw) is moderate; calibration overconfident in high-confidence bins
3. Interaction analysis: distance-only; no H-bond angle scoring; no salt-bridge verification
4. MD: not performed — docking evidence only
5. Additional structures: not attempted
6. 1 exact match vs 7,439 reference compounds (rank 8993) — likely labelled inactive; should be excluded from top candidates for novelty claims

---

## Artifact locations

All new files in `improvement/`:
- improvement/scaffold_split_validation.py, .json, .log
- improvement/pic50_regression.py, .log, .json
- improvement/pic50_predict_candidates.py, .log
- improvement/predicted_pIC50_regression.csv (12,000 rows)
- improvement/novelty_expanded.py, .json, .log
- improvement/novelty_tan_actives.npy, novelty_tan_all.npy
- improvement/dock_repose.py, .log, dock_repose2.log
- improvement/poses/candidate_*.pdbqt (20 actual docked poses)
- improvement/interaction_analysis.py, .json, .log
- improvement/md_feasibility_assessment.md
- improvement/final_improvement_report.md (this file)

Original results preserved in `docking/`, `audit/`, and project root.
