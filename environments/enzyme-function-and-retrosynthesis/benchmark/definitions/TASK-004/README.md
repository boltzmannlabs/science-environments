# Benchmark Definition: efr_clean_new392_temporal_ec

- **Task:** `efr_clean_new392_temporal_ec` (`S`)
- **Verifier Type:** `deterministic_python`
- **Deterministic Check Spec:**
  `deterministic_python` — parse prediction CSV, validate EC formatting and multi-label cardinality, recompute Precision/Recall/F1 and L1–L4 accuracy on all 392 sequences; **anti-cheat gate:** enforce temporal cutoff on training/reference database timestamps and block post-cutoff Swiss-Prot entries from cluster centroids.

## Reference Data
- Held-out paper baselines and metrics: [references.md](../../reference_data/efr_clean_new392_temporal_ec/references.md)
