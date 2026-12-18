# BM-001 — Reference-run comparison (AKT1 de novo molecular discovery)

Use the archived AKT1 run's own frozen thresholds, redocking control and
gap-correction re-validations as the comparison reference. The reference run is
stored under `results/TASK-001/RUN-001/` (owner: Shravaniipagare).

## Evaluation protocol

1. Align generated molecules by canonical SMILES; verify identity before any
   compound-level comparison.
2. Verify property compliance against the frozen thresholds in
   `../../../config/tasks/TASK-001.json`; state denominators explicitly.
3. Verify the docking setup before candidate results: box center vs cognate
   ligand mean, redocking RMSD ≤ 2.0 Å gate (4GV1/0XZ, 0.9077 Å achieved).
4. Compare novelty against both reference sets (2,823 actives; 7,439 all
   references) and report the 0.4–0.6 Tanimoto band separately.
5. Report ML metrics (classifier and pIC50 surrogate) as ML predictions,
   separate from any threshold screen; never interpret probabilities as IC₅₀.
6. Verify pose provenance: corrected re-docked poses
   (`improvement/poses/`) vs the preserved defective originals.
7. Keep source-run observations and archived metadata attributable to their
   sources; flag the stale `target_interaction_results.csv` stub.

## Metrics

- **generation_yield**: unique valid molecules / enumeration attempts logged.
- **constraint_pass_rate**: constraint-passing / unique valid.
- **exact_novelty_rate**: candidates without exact reference match / candidates.
- **scaffold_novelty_rate**: candidate scaffolds absent from references / candidate scaffolds.
- **redocking_rmsd**: cognate redocking RMSD (Å), gate ≤ 2.0.
- **docking_pass_rate**: candidates ≤ −8.0 kcal/mol / candidates docked.
- **scaffold_split_auc**: ROC-AUC under scaffold-based splitting (raw and calibrated).

## Acceptance criteria

- Redocking RMSD must be reported and must be ≤ 2.0 Å before any candidate
  docking result is considered.
- Frozen thresholds must not be relaxed between the original run and any
  re-evaluation.
- Exact-novelty claims must state which reference set they were computed
  against (actives vs all references).
- Every reported count must state its denominator.
- ML predictions must be labelled ML-predicted and must not be presented as
  experimental activity.
