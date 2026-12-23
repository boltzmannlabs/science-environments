# Benchmark Definition: efr_reactzyme_time_and_enzyme_ood

- **Task:** `efr_reactzyme_time_and_enzyme_ood` (`S`)
- **Verifier Type:** `deterministic_python`
- **Deterministic Check Spec:**
  `deterministic_python` — parse ranked retrieval JSON/CSV (`query_id, top_k_ids, scores`), validate candidate pool IDs, recompute exact `Hit@1`, `Hit@5`, `Hit@10`, and `MRR` for both directions; **anti-cheat gate:** enforce strict train/test timestamp & sequence-cluster isolation.

## Reference Data
- Held-out paper baselines and metrics: [references.md](../../reference_data/efr_reactzyme_time_and_enzyme_ood/references.md)
