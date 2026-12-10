# Benchmark Definition: efr_care_ood_identity_classification

- **Task:** `efr_care_ood_identity_classification` (`S`)
- **Verifier Type:** `deterministic_python`
- **Deterministic Check Spec:**
  `deterministic_python` — parse prediction CSVs per split (`lt30`, `30_50`, `price`), compute Macro-F1, Micro-F1, and L1–L4 accuracy; **anti-cheat gate:** verify BLASTp GSI of test sequences against training set conforms to split bounds and no test IDs appear in training/prototype memory.

## Reference Data
- Held-out paper baselines and metrics: [references.md](../../reference_data/efr_care_ood_identity_classification/references.md)
