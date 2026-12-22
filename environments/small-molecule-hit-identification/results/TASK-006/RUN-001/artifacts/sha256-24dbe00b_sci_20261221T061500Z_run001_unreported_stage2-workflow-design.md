# Stage 2 — Workflow design (frozen before Stage 3 execution)

## Strategy
Multi-stage virtual screening against PDB 5RMC nsp13 fragment pocket.

Stage 3 (execution):
1. Curate drug-like screening library (~50–150 molecules, diverse, purchasable-style SMILES from public chemistry priors). Use RDKit-based curation + PubChem-style identity. Baseline control set: fragment 6SU (as co-crystallized anchor) + a known nsp13 inhibitor reference (suramin-class) + a few reference drug-like controls.
2. Dock all candidates (and controls) against 5RMC pocket via Boltzmann Vina_basic_docking (AutoDock Vina, GPU-backed) — primary binding-plausibility engine.
3. Re-score / binding-affinity energy via Boltzmann global_binding_affinity (NESSO) on the top-N and controls (sequence + SMILES, one pair per row).
4. Local QSPR / ADME via RDKit: MW, LogP (Crippen), TPSA, HBD/HBA, rotatable bonds, PAINS/reactive alerts, hERG/AMES/DILI risk score (heuristic, flagged as heuristic), scaffold assignment (Murcko), similarity to 6SU.
5. Stage-4 ranking: composite score = Vina affinity + QSPR affinity + ADME gate + novelty/diversity. Exclude candidates failing ADME or PAINS. Top-10 by composite rank, with scaffold-diversity constraint.
6. Poses: download docked SDF and extract best pose; save representative pose PDBs; manifest with SHA-256.

## Tools (priority order)
- Boltzmann: Vina_basic_docking (primary docking), global_binding_affinity (QSPR rescoring), Butina_Clustering (for library diversity audit), Novelty (novelty check vs fragment).
- Local fallback (documented where Boltzmann tool is unavailable/blocked): RDKit-based scoring (Crippen/PubChem-style) for ADME; RDKit 3D embedding + (if needed) a simple scoring heuristic. Local gnina is present but broken (libcudart missing) — documented as unavailable.

## Controls / QC gates
- QC-1: 5RMC pocket center from fragment 6SU atoms (verified, (-7.09, 19.91, -42.70), radius ~4.3 Å → use box size ~12–14 Å).
- QC-2: fragment 6SU should dock near its co-crystallized position (verify pose RMSD ≤ ~3 Å).
- QC-3: every candidate must parse as valid SMILES (RDKit) and pass drug-likeness filter before docking.
- QC-4: no duplicate SMILES; each candidate gets a unique Murcko scaffold; scaffold count ≥ 5 in top-10.
- QC-5: poses saved + manifest SHA-256.

## Prioritization criteria (Stage 4 ranking)
Composite score (logged inputs, no fabricated numbers):
- Docking affinity: Vina score (lower = stronger) — weight 0.5
- Affinity-QSPR: global_binding_affinity — weight 0.25
- ADME hard gate: MW 150–500, LogP -1..5, TPSA ≤ 120, HBD ≤ 5, HBA ≤ 10, rotB ≤ 10, zero PAINS → reject — weight gate
- Novelty vs 6SU: Tanimoto ≤ 0.5 — weight gate
- Scaffold diversity: top-10 must span ≥ 5 Murcko scaffolds — diversity-aware greedy pick

## Risks / fallbacks
- Boltzmann docking tool blocked/unavailable → fall back to local Vina-style scoring? No local Vina available (gnina broken). Fallback documented as "report and stop" rather than fabricate.
- Boltzmann binding-affinity unavailable → report docking-only ranking with caveat.
- No internet for library curation → use a small hand-curated seed set + RDKit-validated sampling; document.

## Deviations vs 02_workflow_design.md (log in revisions.jsonl)
(empty — design frozen)
