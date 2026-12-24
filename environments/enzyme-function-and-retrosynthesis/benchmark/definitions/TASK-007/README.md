# Benchmark Definition: efr_deepec_proteinfer_ec_bench

- **Task:** `efr_deepec_proteinfer_ec_bench` (`S`)
- **Verifier Type:** `deterministic_python`
- **Deterministic Check Spec:**
  `deterministic_python` — parse standardized prediction CSVs, compute weighted F1, Precision, Recall, and AUPRC using a unified EC-Bench evaluator; **anti-cheat gate:** verify identical threshold-selection rules and strict held-out sequence IDs across compared architectures.

## Reference Data
- Held-out paper baselines and metrics: [references.md](../../reference_data/efr_deepec_proteinfer_ec_bench/references.md)
