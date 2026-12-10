# Benchmark Definition: cascade_kred_gdh_microreactor_ode

- **Task:** `cascade_kred_gdh_microreactor_ode` (`S`)
- **Verifier Type:** `deterministic_python`
- **Deterministic Check Spec:**
  `deterministic_python` — integrate 1D axial PFR/ODE system at the submitted flow rate, feed concentrations, and `Gre2:GDH` loading; verify steady-state conversion `>= 0.90`, cofactor conservation `< 1e-6 M`, TTN calculation, and TEP objective formula.

## Reference Data
- Held-out paper baselines and metrics: [references.md](../../reference_data/cascade_kred_gdh_microreactor_ode/references.md)
