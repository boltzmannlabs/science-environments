# Benchmark Definition: TASK-008

- **Task:** `TASK-008` (`S`)
- **Verifier Type:** `deterministic_python`
- **Deterministic Check Spec:**
  `deterministic_python` — parse Chai-1 PDB/CIF outputs + JSON confidence files, recompute heavy-atom motif RMSD & `scRMSD` via Kabsch alignment, check pairwise protein–ligand distances `>= 1.5 Å`, verify `jobs.json` provenance for LigandMPNN & Chai-1.

## Reference Data
- Held-out paper baselines and metrics: [references.md](../../reference_data/TASK-008-denovo-ame-motif-scaffolding/references.md)
