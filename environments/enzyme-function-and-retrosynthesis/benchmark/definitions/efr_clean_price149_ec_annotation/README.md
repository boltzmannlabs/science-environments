# Benchmark Definition: efr_clean_price149_ec_annotation

- **Task:** `efr_clean_price149_ec_annotation` (`S`)
- **Verifier Type:** `deterministic_python`
- **Deterministic Check Spec:**
  `deterministic_python` — parse prediction CSV (`seq_id, ec_preds, scores`), validate EC string syntax (`^\d+\.\d+\.\d+\.\d+$`), recompute multi-label Precision, Recall, F1, and AUPRC against ground-truth `Price-149` labels; **anti-cheat gate:** reject exact-ID or sequence-hash lookups against Swiss-Prot/KEGG training tables and verify all 149 test IDs are present.

## Reference Data
- Held-out paper baselines and metrics: [references.md](../../reference_data/efr_clean_price149_ec_annotation/references.md)
