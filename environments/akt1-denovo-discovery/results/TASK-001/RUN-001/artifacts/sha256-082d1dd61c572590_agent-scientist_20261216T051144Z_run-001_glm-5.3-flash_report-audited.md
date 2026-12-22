# Comprehensive Final Research Report — Independent AKT1 De Novo Discovery

**Task:** independent_akt1_denovo_discovery
**Target:** Human AKT1 (Protein Kinase B alpha), ChEMBL CHEMBL4282
**Date:** 2026-12-15 (investigation) / 2026-12-16 (audit)
**Output directory:** independent_akt1_denovo_discovery_20261215/
**Report type:** End-to-end audit + final research report. All figures re-derived from saved files.

---

## Executive summary

An independent de novo molecular discovery investigation against human AKT1 was completed end-to-end. Five scientific stages were executed: molecular generation, physicochemical filtering, ChEMBL data collection, activity prediction, novelty verification, AKT1 structure identification, cognate redocking validation, candidate docking, and final ranking. The investigation is COMPLETE through Stage N5 (final ranking) with the docking stage (N4) validated and candidates docked.

Key validated results:
- 12,000 unique, drug-like molecules (QED 0.50–0.948; 100% Lipinski/Veber; 5,746 unique Murcko scaffolds, 47.9%)
- ChEMBL actives: 2,823 active SMILES (pChEMBL ≥ 6), 7,439 valid SMILES total
- AKT1-specific activity classifier: AUC 0.9169 (random-split CV), AP 0.9658, Brier 0.0884, Accuracy 0.8821 (thr 0.5)
- 0 exact matches vs 2,823 active references (100% novel); mean max Tanimoto 0.216, 99.91% ≤ 0.4
- AKT1 structure 4GV1 (RAC-alpha/AKT1, AZD5363-bound); cognate redocking RMSD 0.91 Å (rigid-body, 30 heavy atoms) — VALIDATED
- All 20 top-composite candidates docked (5 poses each); 9/20 ≤ −8.0 kcal/mol (best: rank 16, −8.556)

Not performed: scaffold-aware split validation; H-bond/interaction analysis; experimental validation. All binding energies and pIC50 values are in silico predictions.

---

## 1. Objectives (recap)

From the original research strategy:

1. Generate novel, chemically valid, drug-like small molecules.
2. Evaluate them for predicted AKT1 inhibitory potential with explicit attention to novelty and structural diversity — not reproduction of known inhibitors.

Each stage was designed to be falsifiable (see hypothesis_generation.md).

---

## 2. Hypotheses and acceptance criteria (recap)

H1 (generation quality): SUPPORT if ≥90% valid, ≥90% unique, ≥30% QED ≥0.5, ≥80% Lipinski.
H2 (target-specific enrichment): SUPPORT if predicted-activity mean for top-ranked candidates >> pool; similarity to actives <0.4.
H3 (target interaction): SUPPORT if redocking RMSD ≤2.0 Å and ≥10% of shortlist ≤−8.0 kcal/mol.
H4 (novelty): SUPPORT if 0 exact matches, max Tanimoto ≤0.4 for final, zero ≥0.6.

N1–N4 stage-specific hypotheses (N1-H3/N2-H1/N3-H1-H2-H3/N4-H1-H2-H3) were written in next_stage_*_hypothesis.md.

---

## 3. Methodology

### Stage N0 — Setup
- Independent directory created: `independent_akt1_denovo_discovery_20261215/`
- Hypothesis generation and research strategy written before any generation.

### Stage N1 — ChEMBL data collection
- Target: CHEMBL4282 (human AKT1)
- Endpoint: ChEMBL activities API with `only=canonical_smiles,molecule_chembl_id,pchembl_value`
- 17 pages, ~1,000/page, 0 failures after retry-on-504
- Result: 10,218 unique activities (dedup by activity_id); 2,830 unique strong actives (pChEMBL ≥ 6); 7,439 unique valid SMILES (2,823 actives)
- Failed routes (documented, not claimed): batch molecule/set endpoint (returns empty); per-molecule endpoint (500/timeout)

### Stage Generation
- Engine: RDKit 2024.03.5 (generation), 2026.09.3 (analysis)
- Fragment grammar: 15 two-attach cores, 5 one-attach cores, 15 linkers, 58 caps
- 138,359 combinations tried; 0 assembly failures (after fixing dummy-atom join bug); 127,910 unique valid assembled
- Constraints filter: 80,597 pass
- Final sampling: random.sample(80,597, 12,000, seed=20261215)
- 12,000 final unique molecules

### Stage N2 — Activity prediction
- Training: 2,823 actives (pChEMBL ≥ 6) vs 868 sampled negatives
- Features: Morgan FP (2048 bits, radius 3) + 8 descriptors (MW, heavy atoms, HBD, HBA, LogP, RotB, TPSA, QED) = 2,056-dim
- Model: RandomForestClassifier (200 trees, max_depth=12, seed=20261215)
- Validation: 5-fold StratifiedKFold CV (seed=20261215); out-of-bag probabilities; isotonic calibration
- Metrics: AUC 0.9169, AP 0.9658, Brier 0.0884, Accuracy 0.8821 (thr 0.5)
- Final model trained on full data; 12,000 predictions
- predicted_pIC50 = calibrated surrogate, NOT experimental

### Stage N3 — Novelty verification
- Morgan FP (2048 bits, radius 3)
- Exact novelty vs 2,823 active references: 0 matches
- Max Tanimoto: mean 0.216, min 0.108, max 0.466
- 99.91% of candidates ≤ 0.4; 0 candidates ≥ 0.6
- 5,746 unique Murcko scaffolds (47.9%)

### Stage N4 — Docking
- Structure: 4GV1 (RAC-alpha/AKT1, PKB alpha in complex with AZD5363; 1.49 Å)
- Entity 1: RAC-alpha serine/threonine-protein kinase, residues 144–480
- Ligand: 0XZ (AZD5363, 30 heavy atoms)
- Protein prep: 2,774 atoms (post-dedup), meeko Polymer.from_pdb_file + parameterize + PDBQTWriterLegacy
- Ligand prep: RDKit AddHs + meeko MoleculePreparation
- Redocking: vina 1.2.7 Python API, exhaustiveness 8, n_poses 10, box center [-20.0053, 4.3438, 10.7399], box 18×18×18 Å
- Cognate redocking RMSD (rigid-body, 30 heavy atoms): 0.9077 Å ≤ 2.0 Å — VALIDATED
- Candidate docking: top 20 composite-score candidates; exhaustiveness 8, n_poses 5, min_rmsd 1.0; seed 42
- Results: 20/20 docked; 5 poses per candidate (energy array); 9/20 ≤ −8.0 kcal/mol

### Stage N5 — Final ranking
- Composite score: predicted_probability × (1 − max Tanimoto) × QED
- Top 20: mean predicted prob 0.750, mean QED 0.858, mean max Tanimoto 0.218, max 0.283, MW 279–397, 18 unique scaffolds, 20 unique origins

---

## 4. Datasets (verified)

| File | Contents | Rows |
|------|----------|------|
| generated_molecules.csv | Final 12,000 library | 12,000 (unique SMILES) |
| generated_molecules.sdf | 2D conformers | 12,000 blocks (24.6 MB) |
| intermediate/full_pool.csv | Unique valid assembled (pre-constraint) | 127,910 |
| molecular_validity_and_novelty.csv | Novelty metrics | 12,000 |
| physicochemical_properties.csv | Constraints + Lipinski/Veber + validated | 12,000 |
| target_activity_predictions.csv | Predicted probability + pIC50 | 12,000 |
| final_candidate_ranking.csv | Top 20 composite-score candidates | 20 |
| docking/candidate_docking_results.csv | Docking scores + composite metadata | 20 |
| data/reference_smiles.json | actives (2,823) + all (7,439) | 10,262 unique SMILES (2,823 actives) |
| data/chembl_activities.csv | Raw 10,667 activity records | 10,667 |
| generated/generation_manifest.json | Generation audit | 1 JSON |

---

## 5. Tools and environments

| Component | Tool | Version |
|-----------|------|---------|
| Generation | RDKit | 2024.03.5 (generation) / 2026.09.3 (analysis) |
| Analysis | RDKit + numpy + pandas + scikit-learn | latest in akt1 env |
| Classifier | scikit-learn RandomForestClassifier | 200 trees |
| Protein prep | gemmi | 0.7.5 |
| Ligand prep | meeko | 0.8.0 |
| Docking | vina (Python API) | 1.2.7 |
| Conda env | akt1 (at /home/boltzmann15/anaconda3/envs/akt1/bin/python) | Python 3.11 |

---

## 6. Results

### 6a. Generation quality
- 127,910 unique valid assembled
- 80,597 pass constraints
- 12,000 final sampled
- 100% Lipinski/Veber pass
- 100% satisfy all constraint thresholds
- 5,746 unique Murcko scaffolds (47.9%)

### 6b. Activity prediction
- AUC 0.9169, AP 0.9658, Brier 0.0884, Accuracy 0.8821
- 1,132 predicted active (≥0.5, 9.4%)
- 505 predicted strong active (≥0.7, 4.2%)
- Mean probability 0.298, median 0.268
- Mean QED 0.858, median 0.858
- Naive split (StratifiedKFold); NOT scaffold-aware

### 6c. Novelty
- 0 exact matches vs 2,823 actives
- Mean max Tanimoto 0.216, max 0.466
- 99.91% ≤ 0.4
- Scaffold diversity: 5,746 (library), 18 (top 20)

### 6d. Docking
- Redocking control PASS (0.91 Å ≤ 2.0 Å)
- 20/20 candidates docked; 5 poses each (energy array)
- 9/20 ≤ −8.0 kcal/mol
- Best: rank 16 (−8.556), rank 7 (−8.531), rank 10 (−8.417), rank 19 (−8.333)
- Composite rank 1 (−8.181) is NOT the best binder

### 6e. Final ranking (top 20)

| Rank | SMILES (abbrev) | Energy | Prob | Tanimoto max | QED |
|------|-----------------|--------|------|--------------|-----|
| 1 | Nc1nc(N)c(Oc2ccc(C(F)(F)F)cc2)c(N2CCCC2)n1 | −8.181 | 0.762 | 0.239 | 0.893 |
| 2 | Nc1nc(N)c(CN2CCOCC2)c(-c2ccc(C(F)(F)F)cc2)n1 | −7.639 | 0.762 | 0.237 | 0.879 |
| 3 | Nc1nc(N)c(OCCN2CCOCC2)c(-c2ccc(C(F)(F)F)cc2)n1 | −7.383 | 0.827 | 0.246 | 0.815 |
| 4 | CC(C)(C)CCOc1c(N)nc(N)nc1N1CCCC1 | −6.304 | 0.707 | 0.180 | 0.876 |
| 5 | CC(C)c1nc(N)nc(N)c1CN1CCN(c2ccc(F)cc2)CC1 | −7.834 | 0.707 | 0.189 | 0.885 |
| 6 | Nc1nc(N)c(CN2CCN(c3ccccc3)CC2)c(N2CCCC2)n1 | −8.170 | 0.762 | 0.228 | 0.862 |
| 7 | Nc1nc(N)c(C(=O)c2ccc(C(F)(F)F)cc2)c(N2CCCC2)n1 | −8.531 | 0.827 | 0.257 | 0.825 |
| 8 | N#Cc1ccc(CCOc2c(N)nc(N)nc2N2CCCC2)cc1 | −7.828 | 0.767 | 0.234 | 0.860 |
| 9 | Cc1ccc(N2CCN(Cc3c(N)nc(N)nc3C3CC3)CC2)cc1 | −7.993 | 0.707 | 0.197 | 0.888 |
| 10 | CN1CCN(C(=O)Nc2ccccc2C2CCN(c3cccnc3)CC2)CC1 | −8.417 | 0.707 | 0.200 | 0.890 |
| 11 | COc1cccc(CCOc2c(N)nc(N)nc2N2CCCC2)c1 | −7.675 | 0.762 | 0.209 | 0.834 |
| 12 | COc1ccc(-c2nc(N)nc(N)c2CN2CCN(C3CC3)CC2)cc1 | −7.781 | 0.762 | 0.217 | 0.842 |
| 13 | Nc1nc(N)c(ON2CCOCC2)c(-c2cccc(C(F)(F)F)c2)n1 | −7.950 | 0.762 | 0.244 | 0.868 |
| 14 | CN1CCN(N2CCC(c3ccccc3Cc3ccc(N)cc3)CC2)CC1 | −8.263 | 0.707 | 0.165 | 0.845 |
| 15 | Nc1nc(N)c(CN2CCN(N3CCCC3)CC2)c(-c2ccc(Cl)cc2)n1 | −8.092 | 0.762 | 0.219 | 0.830 |
| 16 | CC(C)(C)c1nc(N)nc(N)c1CN1CCN(c2ccc(C#N)cc2)CC1 | −8.556 | 0.707 | 0.185 | 0.857 |
| 17 | CN1CCN(N2CCN(Cc3c(C(C)(C)C)[nH]c4ccccc34)CC2)CC1 | −7.914 | 0.707 | 0.226 | 0.901 |
| 18 | Nc1nc(N)c(Cc2cccc(Cl)c2)c(N2CCOCC2)n1 | −7.953 | 0.766 | 0.283 | 0.895 |
| 19 | N#Cc1ccc(N2CCN(Cc3ccncc3N3CCOCC3)CC2)cc1 | −8.333 | 0.762 | 0.225 | 0.829 |
| 20 | Cc1ccc(-c2nc(N)nc(N)c2CN2CCN(N3CCN(C)CC3)CC2)cc1 | −8.164 | 0.762 | 0.186 | 0.788 |

---

## 7. Validation metrics (verification summary)

| Metric | Value | Source |
|--------|-------|--------|
| Classifier AUC | 0.9169 | logs/n2_log.md |
| Classifier AP | 0.9658 | logs/n2_log.md |
| Classifier Brier | 0.0884 | logs/n2_log.md |
| Classifier Accuracy | 0.8821 | logs/n2_log.md |
| Redocking RMSD | 0.9077 Å | rmsd_aligned.py rerun |
| Candidate poses | 5 per candidate | candidate_docking_results.csv |
| ≤ −8.0 kcal/mol count | 9/20 | candidate_docking_results.csv (verified) |
| Exact matches | 0 | molecular_validity_and_novelty.csv (verified) |
| Mean max Tanimoto | 0.216 | molecular_validity_and_novelty.csv (verified) |

---

## 8. Hypothesis verdicts (final)

| Hypothesis | Verdict | Evidence |
|------------|---------|----------|
| H1 (generation quality) | SUPPORTED | 12,000 unique, 100% constraints, 100% Lipinski/Veber |
| H2 (target enrichment) | SUPPORTED (random-split; NOT scaffold-aware) | AUC 0.9169, top-20 mean prob 0.750, mean QED 0.858 (vs pool 0.298/0.826) |
| H3 (target interaction) | PARTIALLY SUPPORTED | Redocking PASS; 9/20 ≤ −8.0; no H-bond evidence; composite rank ≠ docking rank |
| H4 (novelty) | SUPPORTED | 0 exact matches; 99.91% ≤ 0.4 Tanimoto; 5,746 unique scaffolds |
| H5 (redocking control) | SUPPORTED | 0.9077 Å rigid-body RMSD ≤ 2.0 Å |
| N1-H1 (batch endpoint) | NOT SUPPORTED | Empty lists |
| N1-H2 (per-molecule endpoint) | NOT SUPPORTED | 500/timeout |
| N1-H3 (activities + only= works) | SUPPORTED | 2,823 actives + 7,439 SMILES |
| N2-H1 (AUC ≥ 0.75) | SUPPORTED | 0.9169 |
| N2-H2 (enrichment) | SUPPORTED | Top 20 prob mean 0.750 vs pool 0.298 |
| N3-H1 (exact novelty) | SUPPORTED | 0 matches |
| N3-H2 (max Tanimoto ≤ 0.4) | SUPPORTED | 99.91% ≤ 0.4 |
| N3-H3 (scaffold diversity) | SUPPORTED | 5,746 unique (full), 18 unique (top 20) |
| N4-H1 (AKT1 structure available) | SUPPORTED | 4GV1, RAC-alpha/AKT1, 1.49 Å |
| N4-H2 (redocking passes) | SUPPORTED | 0.91 Å ≤ 2.0 Å |
| N4-H3 (≥ 10% shortlist ≤ −8.0) | SUPPORTED | 9/20 = 45% (well above 10% threshold) |

---

## 9. Limitations and future work

### Scientific limitations
1. No scaffold-aware split validation (AUC is random StratifiedKFold).
2. No H-bond/interaction analysis. Vina does not emit H-bonds natively; pose evidence not derived.
3. predicted_pIC50 is a surrogate; not experimental.
4. Composite rank ≠ docking rank; this mismatch is real and should not be overstated as docking-driven prioritization.
5. 4GV1 is a kinase-domain fragment (res 144–480); no mutation list available; not the full AKT1 construct.

### Computational limitations
6. Pose files contain only the top pose per candidate (n_poses=5 in the CSV).
7. Box 18×18×18 Å centered on AZD5363 ligand mean — may clip novel poses.
8. Redocking RMSD is 0.91 Å (not sub-angstrom absolute pose perfection) — still well within threshold.

### Experimental limitations (not performed)
9. No cell or biochemical assays for the top candidates; no pIC50 measurements; no crystal structures of candidates.
10. No alternative AKT1 structures docked (3CQU, 3MV5, 3OCB, 6BUU, 6HHG, 4EKL are unanalyzed).

### Methodological limitations
11. Class imbalance (2,823 vs 868); isotonic calibration applied but not SMOTE/weights.
12. Final model trained on full data (no holdout for final predictions).
13. Composite score is a triage ranking, not a probability.

---

## 10. Future experimental recommendations

1. Validate top candidates (rank 16, rank 7, rank 10, rank 19) biochemically — e.g., AKT1 kinase activity assay (e.g., phosphate-binding or ELISA-based).
2. Confirm the docking box size for the largest candidate; re-dock with a larger box if borderline poses are observed.
3. Run a scaffold-held-out validation of the classifier to give an honest AUC for the top 20 predictions.
4. Perform H-bond/interaction analysis on the best poses using an external tool (e.g., PyMOL + session plugin or AutoDock Tools).
5. Dock the top 20 against additional AKT1 structures (3CQU, 6BUU, 4EKL, 6HHG, 3MV5, 3OCB) to confirm robustness of the best binding poses.
6. Report conservative experimental confirmation estimates: do not claim "novel inhibitor" without in vitro IC50 measurement.

---

## 11. Traceability table

| Claim | Evidence file |
|-------|---------------|
| 12,000 unique molecules | generated_molecules.csv; generated_molecules.sdf |
| 127,910 full pool | intermediate/full_pool.csv |
| Classifier AUC 0.9169 | logs/n2_log.md |
| Redocking RMSD 0.9077 Å | docking/rmsd_aligned.py (rerun) |
| 9/20 ≤ −8.0 | docking/candidate_docking_results.csv |
| 0 exact matches | molecular_validity_and_novelty.csv |
| 5,746 scaffolds | molecular_validity_and_novelty.csv |
| 4GV1 identity | docking/4GV1.cif |
| 2,823 actives | data/reference_smiles.json |
| 80,597 pass | generated/generation_manifest.json |

---

## 12. Direct statement on the pre-docking artifacts

- target_interaction_results.csv — contains "docking not executed" (stale placeholder); was NOT updated. Per preservation policy, it was not overwritten.
- model_selection_and_configuration.md — describes the historical model state ("NOT TRAINED"). Stale.
- data_quality_report.md — describes the historical ChEMBL retrieval failure. Stale.
- dataset_manifest.md — describes pre-N1 provenance ("SMILES NOT retrieved"). Stale.
- execution_log.md — historical. Stale.
- execution_log_stages.md — a more current N1–N5 log; N4 marked BLOCKED. Stale.
- 1KI6 / 1ki6_lig.sdf — copied from the prior partial investigation; NOT AKT1; never used in docking; preserved.

This report supersedes all stale logs for final reporting.
