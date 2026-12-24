# Benchmark Definition: efr_ecreact_single_step_retro_roundtrip

- **Task:** `efr_ecreact_single_step_retro_roundtrip` (`S`)
- **Verifier Type:** `deterministic_python`
- **Deterministic Check Spec:**
  `deterministic_python` — parse predicted precursor SMILES + EC token, check RDKit validity, run forward-model round-trip verification against target product, and recompute `Top-1/5` round-trip accuracy; **anti-cheat gate:** reject trivial identity copies (`precursor_smiles == product_smiles`).

## Reference Data
- Held-out paper baselines and metrics: [references.md](../../reference_data/efr_ecreact_single_step_retro_roundtrip/references.md)
