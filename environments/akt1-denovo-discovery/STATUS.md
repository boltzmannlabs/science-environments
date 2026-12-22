# Status — akt1-denovo-discovery / TASK-001 / RUN-001

Run window: 2026-12-15 → 2026-12-17. Owner: Shravaniipagare.
Every claim below is backed by an artifact in `results/TASK-001/RUN-001/artifacts/`
(hash-verified by `scripts/verify_archived_run.py` — read-only integrity/consistency checks against recorded values; no re-execution or coordinate-level recalculation).

## Completed

- **Hypothesis generation** — five falsifiable hypotheses (H1–H5) formulated and
  saved before generation (`hypothesis_generation.md`).
- **N1 reference retrieval** — ChEMBL CHEMBL4282 activities fetched via the
  public API: 10,667 raw records, 10,218 unique activities after dedup,
  2,830 strong actives (pChEMBL ≥ 6), 7,439 unique valid sanitized reference
  SMILES of which 2,823 are actives. Early attempt (SMILES batch endpoint
  failures, 1KI6 structure reuse) documented and superseded by a re-run.
- **De novo generation** — 127,910 unique chemically valid molecules generated
  (RDKit fragment grammar, seed 20261215); 80,597 passed the frozen property
  constraints; 12,000 sampled as the final library (`generated_molecules.sdf`,
  re-parsed 12,000/12,000 OK).
- **N2 activity model** — Random Forest classifier (200 trees, max_depth 12,
  random_state 20261215) on 2,823 actives + 868 negatives: random-split CV
  ROC-AUC 0.9169, AP 0.9658, Brier 0.0884, accuracy 0.8821.
- **Scaffold-split re-validation (gap-correction Task 1)** — ROC-AUC 0.861 raw /
  0.824 calibrated, PR-AUC 0.950 / 0.918, accuracy@0.5 0.783 (train 2,889 rows /
  1,131 scaffolds; test 802 rows / 283 scaffolds). Calibration is overconfident
  in mid-range bins. Random-split numbers retained for comparison.
- **pIC50 regression (Task 2)** — 3,691 usable pChEMBL rows; scaffold-split RF
  regression RMSE 0.861, MAE 0.657, R² 0.541; 12,000 predictions labelled as
  pChEMBL surrogates, never as experimental IC₅₀.
- **N3 novelty + expanded novelty (Task 3)** — 0 exact matches vs 2,823 actives
  (preserved); expanded to 7,439 all-reference set: 1 exact match (rank 8993,
  flagged), 12 candidates ≥ 0.6 Tanimoto vs all refs, 99.58% of candidate
  scaffolds absent from all references.
- **N4 docking + validation (Task 4)** — 4GV1 (RAC-alpha/AKT1, AZD5363-bound,
  1.49 Å) verified via ChEMBL CHEMBL4282 xrefs; 1KI6 rejected (HSV-1 thymidine
  kinase). Box center [−20.0053, 4.3438, 10.7399] matches ligand mean to
  < 1e-12 Å; 18×18×18 Å box. Cognate redocking RMSD 0.9077 Å (≤ 2.0 Å gate)
  validated **before** candidate docking. 20 candidates docked; 9/20 ≤ −8.0
  kcal/mol (corrected from the stale 12/20 in the original report by the audit).
- **Pose-file defect fix** — original `docking/candidates/candidate_*.pdbqt`
  held meeko-prepared intrinsic poses (centered ~0,0,0), not docked poses. All
  20 candidates re-docked via `vina.write_pose()`; corrected poses in
  `improvement/poses/` (20 files), pose centers verified ≈ box center.
  Original defective files preserved untouched.
- **Interaction analysis (Task 5)** — distance-cutoff contact analysis only (no
  invented H-bond geometry): all 20 candidates occupy the ATP pocket
  (min heavy-atom distances 1.88–3.26 Å; 7–11 residues within 4 Å);
  AZD5363-pocket residues (GLU, LYS, ASN, ASP, GLY, VAL, LEU, TYR, MET) all
  appear among contacts.
- **Final candidate reassessment (Task 7)** — composite rank 1 (−8.181 kcal/mol)
  is NOT the best binder; rank 16 (−8.556), rank 7 (−8.531), rank 10 (−8.417)
  and rank 19 (−8.333) are superior. Rank 8993 flagged for exclusion from
  novelty claims.
- **End-to-end audit + improvement reports** — `audit/` (3 documents) and
  `improvement/final_improvement_report.md` document corrections (9/20 not
  12/20; pose defect; hypothesis verdict updates) with all originals preserved.
- **Repository packaging** — this environment directory, branch
  `shravani-therapeutics`, and the owner's `evaluation.json`.

## Partial

- **Molecular dynamics (Task 6)** — assessed, not performed: GROMACS 2025.2 and
  an RTX 3060 12 GB are available and a ~150k-atom solvated system would run at
  10–20 ns/day, but the disk is 98% full (~11 GB free) and no force-field
  preparation was done. Documented in
  `improvement/md_feasibility_assessment.md` with a realistic alternative.
- **pIC50 model generalization** — only the scaffold split was evaluated; the
  random-split regression baseline timed out and is reported as unavailable.

## Archived historical evidence vs. reproducible execution

- **Checked-in archived evidence (verifiable in repo):** All 47 deliverables in
  `results/TASK-001/RUN-001/artifacts/`, `REPORT.md`, `provenance.json`,
  `evaluation.json`, `run.json`, and `config/tasks/TASK-001.json` are
  byte-verified by `scripts/verify_archived_run.py`.
- **External workspace data (unavailable for independent repository verification):**
  Raw datasets and intermediate files listed in `runs/TASK-001/RUN-001/input/manifest.json`
  under `/home/boltzmann15/.sci/profiles/shravani_therapeutics1/workspace/independent_akt1_denovo_discovery_20261215`
  are **not** checked into this repository. Their recorded SHA-256 digests are
  historical records and cannot be independently re-verified by repository users
  (passing `--require-external-datasets` to the verifier fails explicitly when
  the external workspace is absent).

## Unperformed

- Molecular dynamics simulation runs (resource-limited; see above).
- Docking against a second AKT1 structure (3CQU / 3MV5 / 3OCB / 6BUU / 6HHG /
  4EKL candidates identified but not attempted).
- Experimental (biochemical) validation — none performed; all activity claims
  are computational predictions.
