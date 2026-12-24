# Benchmark Definition: cascade_transaminase_ldh_fdh_amination

- **Task:** `cascade_transaminase_ldh_fdh_amination` (`M`)
- **Verifier Type:** `deterministic_python`
- **Deterministic Check Spec:**
  `deterministic_python` — verify stoichiometric matrix rank and moiety conservation; integrate coupled Michaelis–Menten + competitive pyruvate-inhibition ODEs; assert conversion `>= 0.90`, `max([Pyr](t)) <= 5 mM`, and finite-difference perturbation check of reported flux control coefficients ($\sum C^J_{E_i} \approx 1$).

## Reference Data
- Held-out paper baselines and metrics: [references.md](../../reference_data/cascade_transaminase_ldh_fdh_amination/references.md)
