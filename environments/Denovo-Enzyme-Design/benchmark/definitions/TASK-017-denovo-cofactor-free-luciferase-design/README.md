# Benchmark Definition: TASK-017

- **Task:** `TASK-017` (`L`)
- **Verifier Type:** `hybrid_python_plus_judge`
- **Deterministic Check Spec:**
  `hybrid_python_plus_judge` — Python verifies refolded RMSDs, `ipTM`/`iPAE`, ligand pose RMSD, catalytic H-bond distance `<= 3.2 Å`, and Boltz-2 decoy ranking; judge grades hypothesis/planning.

## Reference Data
- Held-out paper baselines and metrics: [references.md](../../reference_data/TASK-017-denovo-cofactor-free-luciferase-design/references.md)
