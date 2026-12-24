# Benchmark Definition: cascade_atp_ppk_mvk_bo

- **Task:** `cascade_atp_ppk_mvk_bo` (`S`)
- **Verifier Type:** `deterministic_python`
- **Deterministic Check Spec:**
  `deterministic_python` — verify BO evaluation log length `<= 16` and parameter bounds; re-simulate the coupled PPK–MVK Michaelis–Menten ODE model at the proposed optimum; assert MVK specific activity `>= 10.2 U·mg^-1`, conversion `>= 0.95`, and moiety conservation `< 1e-6 M`.

## Reference Data
- Held-out paper baselines and metrics: [references.md](../../reference_data/cascade_atp_ppk_mvk_bo/references.md)
