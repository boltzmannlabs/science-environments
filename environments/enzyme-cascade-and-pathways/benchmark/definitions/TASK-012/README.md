# Benchmark Definition: thermo_eg_assimilation_mdf_ecm

- **Task:** `thermo_eg_assimilation_mdf_ecm` (`M`)
- **Verifier Type:** `deterministic_python`
- **Deterministic Check Spec:**
  `deterministic_python` — solve MDF LP and convex ECM optimization (`cvxpy` / `scipy.optimize.minimize` in log-metabolite space) for each EG pathway; verify KKT/optimality tolerance `< 1e-5`, BHAC MDF in `[2.0, 3.0] kJ/mol`, and exact ranking by ECM enzyme cost.

## Reference Data
- Held-out paper baselines and metrics: [references.md](../../reference_data/thermo_eg_assimilation_mdf_ecm/references.md)
