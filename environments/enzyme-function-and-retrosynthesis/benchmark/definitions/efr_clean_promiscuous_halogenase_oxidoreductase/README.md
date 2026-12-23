# Benchmark Definition: efr_clean_promiscuous_halogenase_oxidoreductase

- **Task:** `efr_clean_promiscuous_halogenase_oxidoreductase` (`S`)
- **Verifier Type:** `deterministic_python`
- **Deterministic Check Spec:**
  `deterministic_python` — parse multi-label JSON/CSV (`seq_id -> list[(ec, score)]`), verify multi-EC predictions are supported, recompute multi-label F1, multi-EC recovery rate, and AUROC; **anti-cheat gate:** forbid single-label truncation or majority-EC fallback.

## Reference Data
- Held-out paper baselines and metrics: [references.md](../../reference_data/efr_clean_promiscuous_halogenase_oxidoreductase/references.md)
