# Benchmark Definition: efr_ecreact_forward_ec_prediction

- **Task:** `efr_ecreact_forward_ec_prediction` (`S`)
- **Verifier Type:** `deterministic_python`
- **Deterministic Check Spec:**
  `deterministic_python` — canonicalize predicted & ground-truth product SMILES with RDKit (isomeric canonical SMILES), compute exact `Top-1/3/5` accuracy and SMILES validity rate; **anti-cheat gate:** verify EC-token conditioning is active and zero test-reaction SMILES overlap with training reactions.

## Reference Data
- Held-out paper baselines and metrics: [references.md](../../reference_data/efr_ecreact_forward_ec_prediction/references.md)
