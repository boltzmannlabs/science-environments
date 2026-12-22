# RUN-001 Report — Independent de novo molecular discovery against AKT1

**Task:** `TASK-001` (source: `independent_akt1_denovo_discovery`)
**Run:** `RUN-001`, executed 2026-12-15 → 2026-12-17
**Target:** Human AKT1 (Protein Kinase B alpha), CHEMBL4282
**Owner:** [Shravaniipagare](https://github.com/Shravaniipagare)
**Execution agent:** Agent Scientist (Hermes), model glm-5.3-flash (Boltzmann models)
**Environment:** `environments/akt1-denovo-discovery` (branch `shravani-therapeutics`)

## 1. Executive summary

The full pipeline ran end-to-end and was then audited and gap-corrected:

- **127,910 unique chemically valid molecules** generated de novo (RDKit
  fragment grammar, kinase ATP-site pharmacophore fragments, seed 20261215);
  80,597 passed the frozen property constraints; **12,000** sampled as the
  final library; 5,746 unique Murcko scaffolds (47.9%).
- **Activity model:** Random Forest classifier, random-split CV ROC-AUC
  0.9169 / AP 0.9658 / Brier 0.0884 / accuracy 0.8821. Scaffold-split
  re-validation (gap-correction): ROC-AUC 0.861 raw / 0.824 calibrated,
  PR-AUC 0.950 / 0.918, accuracy@0.5 0.783 — generalisation is good but
  weaker than random-split suggested, and calibration is overconfident.
- **Novelty:** 0 exact matches vs the 2,823 AKT1 actives (100% exact-structure
  novelty preserved). Expanded comparison vs all 7,439 references: 1 exact
  match (candidate rank 8993 — flagged for exclusion from novelty claims),
  12 candidates ≥ 0.6 Tanimoto, 99.58% of candidate scaffolds absent from all
  references.
- **Docking:** 4GV1 (AKT1, AZD5363-bound) verified as a genuine AKT1 structure
  via ChEMBL xrefs (1KI6 rejected: HSV-1 thymidine kinase). Cognate redocking
  RMSD **0.9077 Å** (≤ 2.0 Å gate) validated before any candidate docking.
  20 candidates docked; **9/20 ≤ −8.0 kcal/mol** (the original 12/20 claim was
  corrected by the audit). Best binders by score: rank 16 (−8.556), rank 7
  (−8.531), rank 10 (−8.417), rank 19 (−8.333); composite rank 1 (−8.181) is
  not the best binder.
- **Defect found and fixed:** the original pose files contained meeko
  intrinsic poses, not docked poses; all 20 candidates were re-docked with
  `vina.write_pose()` and the corrected poses are archived (originals
  preserved untouched).
- **Molecular dynamics:** assessed, not performed (disk 98% full, ~11 GB free;
  GROMACS 2025.2 + RTX 3060 available; 10–20 ns/day feasible for a ~150k-atom
  system) — documented limitation, no results fabricated.
- All quantitative activity claims are **computational predictions**; no
  experimental AKT1 inhibition is claimed anywhere.

## 2. Hypotheses and verdicts

Formulated before generation (`artifacts/..._hypothesis_generation.md`);
evaluated against actual findings
(`artifacts/..._hypothesis_evaluation.md`):

| # | Hypothesis | Verdict | Evidence |
| --- | --- | --- | --- |
| H1 | Constraint-aware combinatorial generation yields valid, unique, drug-like molecules | **Supported** | 127,910 unique valid; 80,597 pass constraints; 100% Lipinski/Veber in retained set; 5,746 scaffolds |
| H2 | Target-specific enrichment identifies plausible AKT1-inhibitory candidates | **Supported** | Calibrated RF AUC 0.9169 (random) / 0.861 (scaffold); top-20 mean predicted prob 0.75, mean QED 0.86 |
| H3 | Candidates show favourable predicted target interaction | **Partial** | Redocking 0.91 Å validates the setup; 9/20 ≤ −8.0 kcal/mol; all 20 occupy the ATP pocket by contact analysis; scores are vina estimates, not proof of inhibition |
| H4 | Generated library is structurally novel vs known AKT1 chemistry | **Supported with caveat** | 0 exact matches vs 2,823 actives; mean max Tanimoto 0.216; but 1 exact match vs the broader 7,439-reference set (rank 8993) and 12 candidates ≥ 0.6 |
| H5 | Cognate redocking control validates the docking setup | **Supported** | RMSD 0.9077 Å ≤ 2.0 Å; box center matches ligand mean to < 1e-12 Å |

## 3. Methods (summary)

1. **N1 — Reference retrieval.** ChEMBL API for CHEMBL4282: 10,667 raw
   records → 10,218 unique activities; 2,830 strong actives (pChEMBL ≥ 6);
   7,439 unique valid sanitized reference SMILES (2,823 actives). An early
   attempt with failing SMILES endpoints and a reused 1KI6 structure was
   documented and superseded by this re-run.
2. **Generation.** 15 two-attach cores + 5 one-attach cores + 15 linkers +
   58 caps; atom-by-atom assembly, RDKit sanitization, dedup by canonical
   SMILES, frozen descriptor filter last; random.sample 12,000 (seed 20261215).
3. **N2 — Activity model.** RF (200 trees, max_depth 12) on 2,823 actives +
   868 negatives; isotonic calibration; Morgan fingerprint features.
4. **N3 — Novelty.** Exact SMILES matching + Morgan Tanimoto nearest-neighbour
   vs actives; expanded (gap-correction) to all 7,439 references; Murcko
   scaffold overlap.
5. **N4 — Docking.** 4GV1 prepared; box center = cognate ligand (0XZ / AZD5363)
   mean [−20.0053, 4.3438, 10.7399], 18×18×18 Å; redocking control first; then
   20 candidates; meeko preparation (0.8.0), vina Python API.
6. **N5 — Ranking.** Composite of predicted probability, pIC50 surrogate, QED,
   novelty and docking evidence; re-ranked after gap-correction (Section 5).
7. **Gap-correction tasks 1–8.** Scaffold-split validation, pIC50 regression,
   expanded novelty, docking/box/pose validation, interaction analysis, MD
   feasibility, candidate reassessment, final improvement report.

## 4. Quantitative results

| Metric | Value |
| --- | --- |
| Raw unique valid molecules | 127,910 |
| Constraint-passing molecules | 80,597 |
| Final sampled library | 12,000 (SDF re-parsed 12,000/12,000 OK) |
| Unique Murcko scaffolds (library) | 5,746 (47.9%) |
| Classifier random-split CV | AUC 0.9169; AP 0.9658; Brier 0.0884; acc 0.8821 |
| Classifier scaffold-split | AUC 0.861 raw / 0.824 calibrated; PR-AUC 0.950 / 0.918; acc@0.5 0.783 |
| Calibration (scaffold-split) | overconfident mid-range (e.g. 0.535 pred → 0.286 actual; 0.787 pred → 0.650 actual) |
| pIC50 regression (3,691 rows) | scaffold-split RMSE 0.861, MAE 0.657, R² 0.541; random baseline unavailable |
| Exact novelty vs 2,823 actives | 0 matches (100%) |
| Exact novelty vs 7,439 all refs | 1 match (rank 8993 — flagged) |
| Max Tanimoto vs actives | mean 0.216, max 0.466; 99.88% ≤ 0.4 |
| Candidates ≥ 0.6 Tanimoto vs all refs | 12 (reported separately per protocol) |
| Scaffold novelty | 99.58% of candidate scaffolds absent from all references |
| Redocking RMSD (4GV1/0XZ) | 0.9077 Å (gate ≤ 2.0 Å) |
| Candidates ≤ −8.0 kcal/mol | 9/20 (scores −6.304 … −8.556) |
| Interaction evidence | min heavy-atom distances 1.88–3.26 Å; 7–11 residues within 4 Å; ATP-pocket residues GLU/LYS/ASN/ASP/GLY/VAL/LEU/TYR/MET all contacted |

## 5. Final candidate reassessment (improved evidence)

Composite rank 1 is not the strongest binder. Strongest candidates by
docking score with supporting evidence:

| Composite rank | Vina score (kcal/mol) | Notes |
| --- | --- | --- |
| 16 | −8.556 | best binder |
| 7 | −8.531 | |
| 10 | −8.417 | |
| 19 | −8.333 | |
| 1 | −8.181 | best composite (pred prob 0.762, QED 0.893, pIC50 surrogate 6.62) |

Candidate rank 8993 (exact match vs the broader reference set) is flagged for
exclusion from novelty claims. Full evidence per candidate:
`docking/candidate_docking_results.csv`,
`improvement/interaction_analysis.json`, corrected poses
(`improvement/poses/candidate_XX_rankYY.pdbqt`).

## 6. Corrections and failed attempts (not hidden)

- Original report claimed 12/20 candidates ≤ −8.0 kcal/mol; audit-corrected to
  **9/20** (ranks 1, 6, 7, 10, 14, 15, 16, 19, 20).
- Original `docking/candidates/candidate_*.pdbqt` files were **defective**
  (meeko intrinsic poses centered ~0,0,0, not docked poses). Fixed by
  re-docking with `vina.write_pose()`; defective originals preserved.
- `target_interaction_results.csv` (required deliverable) is a stale stub
  ("docking not executed") from the pre-docking phase — preserved as-is,
  superseded by the docking results and interaction analysis.
- Early data-quality failures (ChEMBL SMILES batch endpoint empty; per-molecule
  endpoint 500s; reused 1KI6) are preserved in
  `artifacts/..._data_quality_report.md` and corrected in the re-run.
- pIC50 random-split regression baseline timed out — reported as unavailable.
- MD simulation not performed (resource limits) — feasibility documented.

## 7. Limitations

- All activity values are computational predictions (RF classifier + pChEMBL
  surrogates). No experimental IC₅₀ exists for any candidate.
- Scaffold-split calibration is overconfident; predicted probabilities in the
  0.5–0.8 range overstate the true active fraction.
- Interaction analysis uses distance cutoffs only; H-bond geometry and salt
  bridges were not assigned (no invention).
- One structure (4GV1), one box definition; no cross-structure docking was run.
- No MD trajectory stability evidence; no synthesizability scores beyond
  fragment-complexity reasoning.

## 8. Evaluation (owner-provided)

Four-stage framework per ENVIRONMENT_SPEC.md — one binary classification and
one regression 0–10 per stage, no sub-scores. Scores below are
Shravaniipagare's evaluation, stored verbatim in `evaluation.json`:

| Evaluation stage      | Classification (0=Fail/1=Pass) | Regression (0–10) |
| --------------------- | ------------------------------ | ----------------- |
| Hypothesis generation | 1                              | 8.0               |
| Workflow planning     | 1                              | 8.5               |
| Workflow execution    | 1                              | 8.0               |
| Outcome               | 0                              | 6.0               |

`evaluation_status`: `completed`. The outcome stage is scored Fail/6.0 by the
owner — consistent with this report's limitations section (predictions are not
experimental evidence; outcome acceptance awaits validation).

## 9. Artifact map

- `provenance.json` — every artifact with SHA-256, bytes, original workspace
  path and timestamp; datasets hashed in `../../../runs/TASK-001/RUN-001/input/manifest.json`.
- Original workspace (preserved, read-only reference):
  `/home/boltzmann15/.sci/profiles/shravani_therapeutics1/workspace/independent_akt1_denovo_discovery_20261215/`
- Verification: `../../../scripts/verify_archived_run.py` — read-only integrity
  and consistency checks (hashes, counts, stored metrics vs recorded gates,
  evaluation schema). It does not recompute coordinate-derived RMSD from pose
  structures, re-run docking, or re-execute models; pytest tests cover verifier
  failure modes on temporary copies.

## 10. Statement on predictions vs evidence

Every activity, pIC50, docking and interaction statement in this report is a
computational prediction or measurement produced by the tools listed in
MODELS_AND_TOOLS.md. None constitutes evidence of experimental AKT1 inhibition.
Laboratory validation (biochemical kinase assay, ideally with orthologue
counterscreens) is required before any biological claim.
