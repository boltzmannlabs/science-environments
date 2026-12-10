# Benchmark Definition: efr_enzrank_nonnative_substrate_ranking

- **Task:** `efr_enzrank_nonnative_substrate_ranking` (`S`)
- **Verifier Type:** `deterministic_python`
- **Deterministic Check Spec:**
  `deterministic_python` — parse ranked enzyme–substrate prediction CSV (`rxn_id, enzyme_id, substrate_smiles, score, label`), validate substrate SMILES via RDKit, and recompute positive/negative recovery, `AUROC`, and `Hit@5`; **anti-cheat gate:** verify scrambled/non-active decoy pairs are strictly separated from training folds.

## Reference Data
- Held-out paper baselines and metrics: [references.md](../../reference_data/efr_enzrank_nonnative_substrate_ranking/references.md)
