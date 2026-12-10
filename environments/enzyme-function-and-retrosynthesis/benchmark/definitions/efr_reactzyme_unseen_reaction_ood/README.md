# Benchmark Definition: efr_reactzyme_unseen_reaction_ood

- **Task:** `efr_reactzyme_unseen_reaction_ood` (`M`)
- **Verifier Type:** `hybrid_python_plus_judge`
- **Deterministic Check Spec:**
  `hybrid_python_plus_judge` — Python verifies Tanimoto/DRFP reaction similarity separation between train and test splits, recomputes `Hit@1/5/10`, `MRR`, `AUROC`, and bootstrap CIs; judge evaluates generalization failure modes across EC classes in `REPORT.md`.

## Reference Data
- Held-out paper baselines and metrics: [references.md](../../reference_data/efr_reactzyme_unseen_reaction_ood/references.md)
