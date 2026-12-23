# Benchmark Definition: cascade_molnupiravir_rk_kinase_ode

- **Task:** `cascade_molnupiravir_rk_kinase_ode` (`S`)
- **Verifier Type:** `deterministic_python`
- **Deterministic Check Spec:**
  `deterministic_python` — parse stoichiometric matrix $N$ and submitted enzyme-loading vector; re-integrate the stiff ODE system (`scipy.integrate.solve_ivp`, Radau/BDF) from $t=0$ to $t_{\text{end}}$; assert element-wise carbon/nitrogen/phosphate/adenosine conservation `< 1e-6 M`, conversion `>= 0.90`, and STY calculation matches reported titer/volume/time.

## Reference Data
- Held-out paper baselines and metrics: [references.md](../../reference_data/cascade_molnupiravir_rk_kinase_ode/references.md)
