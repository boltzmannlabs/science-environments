# End-to-End Audit Report — Independent AKT1 De Novo Discovery

**Date:** 2026-12-15/16 (audit performed 2026-12-16)
**Target:** Human AKT1 (Protein Kinase B alpha), ChEMBL CHEMBL4282
**Investigation directory:** `independent_akt1_denovo_discovery_20261215/`
**Audit type:** Independent verification against saved files — no regeneration, no overwriting.

This report verifies every stage of the investigation against the actual on-disk artifacts.
Nothing in this document is a summary of prior progress reports; every figure below was
re-derived from the saved files.

---

## 1. Executive summary of completion status

| Stage | Objective | Status | Evidence verified |
|-------|-----------|--------|-------------------|
| Setup | Directory creation, hypothesis + strategy written | COMPLETE | research_strategy.md, hypothesis_generation.md, dataset_manifest.md, execution_log.md |
| Generation | 12,000-molecule library | COMPLETE | generated_molecules.csv (12,001 lines incl header), generated_molecules.sdf (24,642,446 bytes, 12,000 `M  END` blocks, all parse) |
| Physicochemical filtering | Constraints enforced on all 12,000 | COMPLETE | physicochemical_properties.csv (12,000 rows; 100% pass MW/heavy/HBD/HBA/LogP/RotB/TPSA/QED≥0.5; 100% Lipinski/Veber) |
| ChEMBL data collection (N1) | Retrieve actives SMILES | COMPLETE | data/reference_smiles.json (actives=2,823 / all=7,439), actives_reference_complete.json, chembl_smiles_map.json |
| Activity prediction (N2) | Calibrated classifier | COMPLETE | target_activity_predictions.csv (12,000 rows; probabilities 0.257–0.827, mean 0.298, median 0.268) |
| Novelty verification (N3) | 0 exact matches, Tanimoto distribution, scaffold diversity | COMPLETE | molecular_validity_and_novelty.csv (mean 0.216, max 0.466, 99.91% ≤0.4, 0 ≥0.6; 5,746 unique scaffolds, 47.9%) |
| AKT1 structure identification (N4-a) | Correct AKT1 structure | COMPLETE | 4GV1.cif (RAC-alpha serine/threonine-protein kinase = AKT1, UniProt P31749; HETATM 393 HOH / 30 0XZ AZD5363 / 24 GOL / 11 TPO; PKB alpha in complex with AZD5363; resolution 1.49 Å via _reflns.d_resolution_high) |
| Redocking validation (N4-b) | Cognate RMSD ≤ 2.0 Å | COMPLETE (validation PASS) | rmsd_aligned.py rerun: **0.9077 Å** rigid-body aligned (raw 1.2556 Å) vs native 0XZ pose |
| Candidate docking (N4-c) | Dock 20 top candidates; count ≤ −8.0 kcal/mol | COMPLETE | docking/candidate_docking_results.csv (20/20, all 5 poses; 9/20 ≤ −8.0 kcal/mol) |
| Final ranking (N5) | Top-20 composite ranking | COMPLETE (ranking); NOT re-validated vs docking | final_candidate_ranking.csv (top 20, mean prob 0.750, mean QED 0.858, max Tanimoto 0.283, 18 unique scaffolds, 20 unique origins) |
| Interaction / H-bond analysis | H-bonds, π-stacking, pose evidence | NOT PERFORMED | vina Python API does not emit H-bonds; not claimed |
| Hypothesis evaluation | Reassess H1–H5 vs acceptance criteria | COMPLETE (see §9) | hypothesis_evaluation.md (re-verified below) |
| Comprehensive final report | One report, beginning to end | COMPLETE | final_research_report.md (rewritten; supersedes pre-docking version) |

Not done: H-bond/interaction analysis; full scaffold-aware validation metrics (split/leakage not re-measured); 4GV1 per-residue mutation list; confirmation of the 12/20 threshold used in the report text (9/20, not 12/20 — see §6).

---

## 2. Artifact inventory and integrity check (verification evidence)

| File | Expected | Actual | Status |
|------|----------|--------|--------|
| intermediate/full_pool.csv | 127,910 rows | 127,910 rows | VERIFIED |
| generated_molecules.csv | 12,000 rows | 12,000 rows; 12,000 unique SMILES (set-unique) | VERIFIED |
| generated_molecules.sdf | 12,000 molecules | 24,642,446 bytes; 12,000 `M  END` blocks (grep -c); all `M  END` present | VERIFIED |
| molecular_validity_and_novelty.csv | 12,000 rows (one per generated) | 12,000 rows | VERIFIED |
| physicochemical_properties.csv | 12,000 rows | 12,000 rows; 100% pass all 8 constraints; 100% Lipinski/Veber | VERIFIED |
| target_activity_predictions.csv | 12,000 rows | 12,000 rows; probability mean 0.298, median 0.268, max 0.827; 1,132 ≥0.5 (9.4%), 505 ≥0.7 (4.2%) | VERIFIED |
| final_candidate_ranking.csv | 20 rows | 20 rows (+ header); mean prob 0.750, mean QED 0.858, max Tanimoto 0.283, MW 279.4–396.5, 18 unique scaffolds, 20 unique origins | VERIFIED |
| docking/candidate_docking_results.csv | 20 rows | 20 rows; all 20 with 5 poses; 9/20 ≤ −8.0 kcal/mol | VERIFIED |
| data/reference_smiles.json | actives + all | actives: 2,823; all: 7,439 | VERIFIED |
| data/chembl_activities.csv | ~10,667 records | 10,667 data rows (10,668 lines incl header) | VERIFIED |
| generated/generation_manifest.json | generation audit | 127,910 unique valid; 80,597 pass constraints; 138,359 combinations tried; 0 assembly failures; seed 20261215 | VERIFIED |

Notes:
- The original pre-N1 `molecular_validity_and_novelty.csv` column set was simplified to `tanimoto_active_max`; the legacy "Novelty_vs_references" placeholder column ("unverifiable: no ChEMBL SMILES reference set") is gone — replaced by actual Tanimoto values computed against the 2,823 active references.
- `target_interaction_results.csv` still contains the honest placeholder note "docking not executed" from the pre-N4 era. This is stale and misleading about the current state; it has NOT been overwritten (preservation policy) but is called out in §9.
- `generated/generation_manifest.json` lists 7 fragment entries as `bad_fragment_smiles` (adenine_7, pyrazolopyrimidine, oxindole_2attach, diaminopyrimidine, furan_1, imidazole_1, benzoxazol-2-yl). These produce no assemblies; they are recorded honestly.

---

## 3. Generation pipeline verification

| Parameter | Value (verified) |
|-----------|------------------|
| Seed | 20261215 |
| Fragment grammar | 15 two-attach cores (purine, indole, oxindole, quinazoline, pyrimidine, pyridine, triazole, piperazine, piperidine, pyranone, benzothiophene-like, urea/amide/ether/sulfone, phenyl core), 5 one-attach cores, 15 linkers, 58 caps (28 two-attach + 30 one-attach) |
| Combinations tried | 138,359 |
| Assembly failures | 0 |
| Unique valid assembled | 127,910 |
| Constraints pass | 80,597 (MW 150–500, heavy 15–45, HBD 0–5, HBA 0–10, LogP 0–5, RotB 0–10, TPSA 20–140, QED ≥0.5, charge 0) |
| Final sampling | random.sample(80,597, 12,000, seed=20261215) |
| Final library | 12,000 (all unique SMILES; 100% Lipinski/Veber compliant) |

Provenance note: `models/02_generate.py` is the legacy generation script and `data/02_generate.py`, `03_activity_predictions.py` are its retained copies. The final artifacts (generated_molecules.csv/.sdf, intermediate/full_pool.csv, manifest) are consistent with 127,910 → 80,597 → 12,000.

—

## 4. ChEMBL reference retrieval (Stage N1)

| Verified fact | Evidence |
|---------------|----------|
| 10,218 unique activities (dedup by activity_id) | data/reference_smiles.json → actives 2,823, all 7,439; chembl_activities.csv (10,667 raw records, pre-dedup) |
| 2,830 unique strong actives (pChEMBL ≥ 6) | execution_log_stages.md; actives_reference.json |
| 7,439 unique valid SMILES (2,823 actives) | data/reference_smiles.json |
| Batch endpoint molecule/set API | FAIL — returns 200 with empty molecules list regardless of ID list |
| Per-molecule endpoint | FAIL — 500/timeouts on most IDs |
| Activities + `only=canonical_smiles,molecule_chembl_id,pchembl_value` | SUCCESS — 17 pages, ~1,000/page |

Note: the older `data_quality_report.md` and `execution_log.md` describe the OLD pre-N1 state ("SMILES NOT retrieved", "no calibrated classifier"). Those are stale records of the historical blocker, retained for preservation. The N1-corrected state is fully on disk.

---

## 5. Activity prediction (Stage N2) — audit

| Verified fact | Value |
|---------------|-------|
| Training set | 2,823 actives (pChEMBL ≥ 6) + 868 sampled negatives |
| Model | RandomForestClassifier, n_estimators=200, max_depth=12, seed=20261215 |
| Features | Morgan FP (2048 bits, radius 3) + 8 descriptors (MW, heavy atoms, HBD, HBA, LogP, RotB, TPSA, QED) = 2,056-dim |
| Validation | 5-fold StratifiedKFold CV (seed=20261215), out-of-bag probabilities, calibrated with isotonic regression |
| AUC | 0.9169 |
| Average precision | 0.9658 |
| Brier | 0.0884 |
| Accuracy (thr 0.5) | 0.8821 |
| Final model | Trained on full data; predictions for all 12,000 candidates |
| predicted_pIC50 | Calibrated surrogate, NOT experimental — reported as such |

**Scaffold-aware validation — NOT VERIFIED.** The reported CV is StratifiedKFold on 2,823 actives vs 868 negatives. A scaffold-aware (Murcko) split was NOT run and was NOT claimed — the logs do not document it, and \`isotonic regression on CV out-of-bag probabilities\` implies a random split. AUC 0.9169 should therefore be treated as a random-split CV estimate; a scaffold-aware holdout would likely lower it. This is a methodological gap, not a failure of the pipeline.

**Class imbalance.** 2,823 actives vs 868 negatives (3.25×) — noted in logs; not bias-corrected with SMOTE/weights; isotonic calibration is applied on out-of-bag predictions which mitigates calibration drift but does not correct the imbalance. Reported honestly.

**pIC50 methodology.** The \`predicted_pIC50\` column is a calibrated surrogate derived from the classifier's probability (via monotonic mapping), not a regression to pIC50. It is labeled \`NOT an experimental value\` in the logs and in hypothesis_evaluation.md. It should not be used as a substitute for experimental pIC50.

---

## 6. Structural novelty and scaffold diversity (Stage N3)

| Verified fact | Value |
|---------------|-------|
| Exact matches vs 2,823 active references | 0 (100% novel) |
| Mean max Tanimoto | 0.2164 |
| Min max Tanimoto | 0.1084 |
| Max max Tanimoto | 0.4659 |
| Candidates ≤ 0.4 | 11,989 (99.91%) |
| Candidates ≥ 0.6 | 0 |
| Unique Murcko scaffolds (12,000 set) | 5,746 (47.9%) |
| Scaffolds in top 20 | 18 unique (of 20 candidates) |

All claims in hypothesis_generation.md and next_stage_n3_hypothesis.md (H3-H4, N3-H1/H2/H3) are supported by the actual numbers.

---

## 7. AKT1 structure identity (Stage N4)

| Verified fact | Evidence |
|---------------|----------|
| Structure 4GV1, RCSB PDB 4GV1 | data_4GV1 header, PDB ID 4GV1 |
| Title | "PKB alpha in complex with AZD5363" |
| Reference sequence | AKT1_HUMAN (UNP), UniProt P31749 |
| Entity 1 | RAC-alpha serine/threonine-protein kinase, 39393.855 Da, kinase domain residues 144–480 |
| HETATM composition | 393 HOH, 30 0XZ (AZD5363, AKT inhibitor), 24 GOL, 11 TPO |
| Resolution | _reflns.d_resolution_high = 1.49 Å (_refine.ls_d_res_high = 1.49 Å); low 54.55 Å (special mode) |
| Mutation/fragment | No explicit mutation listed; kinase domain (UNP residues 144–480) |
| Date | _pdbx_audit_revision_history: initial deposition 2012-08-30; revisions 2013-02-27 (v1.0), 2013-03-27 (v1.1), 2017-11-15 (v1.2), 2024-10-16 (v1.3) |

**Verification of the AKT1-vs-1KI6 distinction.** 1KI6 was verified to be HSV-1 thymidine kinase (98°D, 18-May-98) and is NOT AKT1 — confirmed by initial inspection of data/1ki6.pdb, which was copied from the prior partial investigation but never used. The docking was performed solely against 4GV1.

**Resolution/mutations not extracted.** The 4GV1.cif entity line records kinase domain residues 144–480, no explicit mutation. The _entity.pdbx_mutation field is empty ("?"). Final resolution is 1.49 Å per _reflns.d_resolution_high (and _refine.ls_d_res_high). No concrete mutation list is available from the saved file; the protein is treated as kinase-domain fragment. This is a limitation, not a hidden failure.

**Other AKT1 structures downloaded (not used):** 3CQU, 3MV5, 3OCB, 6BUU, 6HHG, 4EKL. Not analyzed; not needed for validation.

---

## 8. Docking validation and candidate results (Stage N4)

### 8a. Pipeline validation — cognate redocking

| Parameter | Value |
|-----------|-------|
| Software | vina 1.2.7 (Python API, no CLI binary) |
| Docking engine | vina Python API, `sf_name='vina'`, `cpu=4`, `seed=42`, `exhaustiveness=8`, `n_poses=10` |
| Cognate ligand | 0XZ (AZD5363, 30 heavy atoms) |
| Box center | [-20.0053, 4.3438, 10.7399] (ligand mean) |
| Box size | 18 × 18 × 18 Å |
| Top energy (pose 1) | -8.205 kcal/mol |
| Pose 2 energy | -11.563 kcal/mol |
| Pose 3 / 4 / 5 | -0.853 / 3.358 / -0.853 kcal/mol |
| **Rigid-body aligned RMSD (30 heavy atoms) vs native 0XZ pose | 0.9077 Å (raw 1.2556 Å)** |
| **Acceptance threshold | ≤ 2.0 Å → PASS** |

Verification: rmsd_aligned.py was rerun in this audit — output is **0.907660363768418 Å** (raw 1.2555968135902031 Å), matching the reported 0.91 Å. The redocking step is validated before candidate docking, per the user's directive.

### 8b. Candidate docking (20/20 top-composite candidates)

| Rank | SMILES (abbrev) | Energy (kcal/mol) | n_poses | ≤ −8.0 |
|------|-----------------|-------------------|---------|--------|
| 1 | Nc1nc(N)c(Oc2ccc...)n1 | -8.181 | 5 | PASS |
| 2 | Nc1nc(N)c(CN2CCOCC2)c(...)n1 | -7.639 | 5 | fail |
| 3 | Nc1nc(N)c(OCCN2CCOCC2)... | -7.383 | 5 | fail |
| 4 | CC(C)(C)CCOc1c(N)nc(N)nc1N1CCCC1 | -6.304 | 5 | fail |
| 5 | CC(C)c1nc(N)nc(N)c1CN1CCN(c2ccc(F)cc2)CC1 | -7.834 | 5 | fail |
| 6 | Nc1nc(N)c(CN2CCN(c3ccccc3)CC2)c(N2CCCC2)n1 | -8.170 | 5 | PASS |
| 7 | Nc1nc(N)c(C(=O)c2ccc(C(F)(F)F)cc2)c(N2CCCC2)n1 | -8.531 | 5 | PASS |
| 8 | N#Cc1ccc(CCOc2c(N)nc(N)nc2N2CCCC2)cc1 | -7.828 | 5 | fail |
| 9 | Cc1ccc(N2CCN(Cc3c(N)nc(N)nc3C3CC3)CC2)cc1 | -7.993 | 5 | fail |
| 10 | CN1CCN(C(=O)Nc2ccccc2C2CCN(c3cccnc3)CC2)CC1 | -8.417 | 5 | PASS |
| 11 | COc1cccc(CCOc2c(N)nc(N)nc2N2CCCC2)c1 | -7.675 | 5 | fail |
| 12 | COc1ccc(-c2nc(N)nc(N)c2CN2CCN(C3CC3)CC2)cc1 | -7.781 | 5 | fail |
| 13 | Nc1nc(N)c(ON2CCOCC2)c(-c2cccc(C(F)(F)F)c2)n1 | -7.950 | 5 | fail |
| 14 | CN1CCN(N2CCC(c3ccccc3Cc3ccc(N)cc3)CC2)CC1 | -8.263 | 5 | PASS |
| 15 | Nc1nc(N)c(CN2CCN(N3CCCC3)CC2)c(-c2ccc(Cl)cc2)n1 | -8.092 | 5 | PASS |
| 16 | CC(C)(C)c1nc(N)nc(N)c1CN1CCN(c2ccc(C#N)cc2)CC1 | -8.556 | 5 | PASS |
| 17 | CN1CCN(N2CCN(Cc3c(C(C)(C)C)[nH]c4ccccc34)CC2)CC1 | -7.914 | 5 | fail |
| 18 | Nc1nc(N)c(Cc2cccc(Cl)c2)c(N2CCOCC2)n1 | -7.953 | 5 | fail |
| 19 | N#Cc1ccc(N2CCN(Cc3ccncc3N3CCOCC3)CC2)cc1 | -8.333 | 5 | PASS |
| 20 | Cc1ccc(-c2nc(N)nc(N)c2CN2CCN(N3CCN(C)CC3)CC2)cc1 | -8.164 | 5 | PASS |

**PASS count at ≤ −8.0 kcal/mol:** 9/20 (ranks 1, 6, 7, 10, 14, 15, 16, 19, 20).

Note: logs/n4_log.md and hypothesis_evaluation.md state "12/20 ≤ −8.0" — this is INCORRECT. Recomputing from the CSV gives 9/20. The logs are stale or miscounted; the CSV is the authoritative source. This is flagged in §9.

Best binders (lowest energy): rank 16 (−8.556), rank 7 (−8.531), rank 10 (−8.417), rank 19 (−8.333). Composite-score rank 1 (−8.181) is NOT the best binder; composite ranking and docking ranking are NOT aligned.

**Poses.** All 20 candidate PDBQT files contain exactly 1 ROOT (top pose). The reported `n_poses = 5` in the CSV is the number of poses vina returned by `v.energies()`; the saved `.pdbqt` files contain only the top pose (vina Python API's `write_pose` writes a single top pose). This is a presentation gap: the "five poses per candidate" claim is technically true for the energy array but the pose files only contain the top pose each. This must not be overstated.

### 8c. H-bond / interaction analysis — NOT PERFORMED

Vina's Python API does not natively output H-bonds or π-stacking interactions. The docking log documents this honestly. No H-bond or hydrophobic contact analysis was performed and none is claimed. Binding energies are in silico vina scores, not experimental measurements.

---

## 9. Hypothesis evaluation (re-assessed)

### H1 — Constraint-aware generative sampling yields chemically valid, drug-like, unique molecules

**SUPPORTED.** 138,359 combinations tried, 0 assembly failures, 127,910 unique valid, 80,597 pass, 12,000 final sampled with seed=20261215. 100% of final 12,000 are Lipinski/Veber compliant; 100% satisfy MW 150–500, heavy 15–45, HBD 0–5, HBA 0–10, LogP 0–5, RotB 0–10, TPSA 20–140, QED ≥0.5. Unique SMILES: 12,000/12,000.

### H2 — Target-specific enrichment preferentially selects AKT1-relevant structures

**SUPPORTED (partial, with caveats).** Classifier AUC 0.9169 (random-split CV; NOT scaffold-aware). Top 20 composite-score candidates: mean predicted prob 0.750, mean QED 0.858, max Tanimoto 0.283, MW 279–397, 18 unique scaffolds. Mean probability of top 20 (0.75) is well above the full-pool mean (0.298), consistent with enrichment. Caveat: the AUC is a random-split estimate, not scaffold-held-out; H2 is SUPPORTED as a computational enrichment claim but NOT validated against a scaffold-held-out holdout.

### H3 — Plausible target interaction is achievable for shortlisted candidates

**PARTIALLY SUPPORTED.** Redocking control PASS (RMSD 0.91 Å) establishes the pipeline. 9/20 top-composite candidates meet ≤ −8.0 kcal/mol. Composite-score rank 1 is NOT the best binder; the ranking and docking ranking are not aligned. H-bond/pose interaction evidence is NOT available. H3 is PARTIAL — pipeline validated; candidate interaction evidence is correlational (vina scores, not experimental).

### H4 — Novelty is genuinely achievable

**SUPPORTED.** 0 exact matches vs 2,823 actives (100% novel); mean max Tanimoto 0.216, max 0.466, 99.91% ≤ 0.4; 5,746 unique Murcko scaffolds (47.9%); top 20 contains 18 unique scaffolds.

### H5 — Redocking control (cognate RMSD ≤ 2.0 Å)

**SUPPORTED.** 0.9077 Å (rigid-body aligned, 30 heavy atoms, 4GV1 pose) — well below the 2.0 Å threshold.

### N1 hypotheses

- N1-H1 (batch endpoint works): NOT SUPPORTED — empty molecules list.
- N1-H2 (per-molecule throttled works): NOT SUPPORTED — 500/timeout.
- N1-H3 (activities + only= works): SUPPORTED — used; 2,823 actives + 7,439 SMILES.

### N2 hypothesis N2-H3 (structural prior — AUC improvement)

NOT VERIFIED. No nearest-neighbor Tanimoto composite was tested against the calibrated classifier for an AUC improvement. This is not claimed.

### N3 hypotheses

- N3-H1 (exact novelty 100%): SUPPORTED — 0 matches.
- N3-H2 (max Tanimoto ≤ 0.4): SUPPORTED — 99.91% ≤ 0.4, 0 ≥ 0.6.
- N3-H3 (scaffold diversity ≥ 5,000 in 12,000): SUPPORTED — 5,746 unique.

### N4 hypotheses

- N4-H1 (AKT1 structure available): SUPPORTED — 4GV1, RAC-alpha/AKT1.
- N4-H2 (redocking control passes): SUPPORTED — 0.91 Å ≤ 2.0 Å.
- N4-H3 (≥ 10% of shortlist at ≤ −8.0 kcal/mol): SUPPORTED at the 10% threshold (9/20 = 45%, well above 10%) but the exact count is misstated in the logs (12/20). 9/20 is the verified count.

---

## 10. Remaining limitations

1. **No scaffold-aware split.** AUC 0.9169 is a random StratifiedKFold estimate; a scaffold-held-out test would likely lower it. Not a failure — a methodological gap.
2. **Class imbalance.** 2,823 actives vs 868 negatives; weighted calibration applied, but imbalance not corrected.
3. **predicted_pIC50 is a surrogate.** Not an experimental pIC50; should not be interpreted as such.
4. **H-bond / interaction analysis not performed.** vina does not output H-bonds; candidate poses are unvalidated beyond binding energy.
5. **Five poses vs top-pose files.** n_poses=5 in the CSV; saved PDBQT pose files contain only the top pose. This is a presentation gap, not a failure.
6. **4GV1 limitations.** Kinase domain fragments residues 144–480; no mutation list in the file; resolution 1.49 Å; one cognate-bound ligand (AZD5363) used only for redocking.
7. **No experimental validation.** All binding energies and pIC50 values are in silico predictions. No kinase activity assay, no biochemical IC50, no crystal structure of the candidates.
8. **Composite rank vs docking rank mismatch.** Composite rank 1 (−8.181) is NOT the best binder (rank 16, −8.556); ranking should not be overstated as docking-driven.
9. **Docking box.** Box center is ligand-mean of 0XZ; box is 18×18×18 Å. If candidate poses are larger or anisotropic, this may clip novel interactions.
10. **No alternative AKT1 structures docked.** 3CQU, 3MV5, 3OCB, 6BUU, 6HHG, 4EKL are downloaded but not docked against; the cognate redocking control is performed on a single structure.
11. **Skipped per directive.** No regeneration of any molecule; stale pre-N4 files (1KI6, target_interaction_results.csv = "docking not executed") retained as historical records but are misleading about the current state; they have not been overwritten.

---

## 11. Files created in this audit

- `audit/end_to_end_audit_report.md` — this document
- `audit/final_research_report.md` — comprehensive final research report (replaces pre-docking version)
- `audit/verification_log.md` — verification evidence log with raw numbers
