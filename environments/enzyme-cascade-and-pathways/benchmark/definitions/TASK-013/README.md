# Benchmark Definition: thermo_equilibrator3_mdf_central_carbon

- **Task:** `thermo_equilibrator3_mdf_central_carbon` (`S`)
- **Verifier Type:** `deterministic_python`
- **Deterministic Check Spec:**
  `deterministic_python` — verify stoichiometric matrix and metabolite concentration bounds (`1 µM – 10 mM`, cofactors fixed to physiological ratios); solve the MDF linear program (`scipy.optimize.linprog` / `cvxpy`) using the reported $\Delta_r G'^\circ$ vector and assert `|MDF_reported - MDF_solved| < 1e-3 kJ/mol` and bottleneck set match.

## Reference Data
- Held-out paper baselines and metrics: [references.md](../../reference_data/thermo_equilibrator3_mdf_central_carbon/references.md)
