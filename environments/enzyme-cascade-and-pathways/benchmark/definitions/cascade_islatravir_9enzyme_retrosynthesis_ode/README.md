# Benchmark Definition: cascade_islatravir_9enzyme_retrosynthesis_ode

- **Task:** `cascade_islatravir_9enzyme_retrosynthesis_ode` (`L`)
- **Verifier Type:** `hybrid_python_plus_judge`
- **Deterministic Check Spec:**
  `hybrid_python_plus_judge` — (1) `deterministic_python`: parse 9-enzyme stoichiometric matrix, integrate full stiff ODE system, verify conversion `>= 0.85`, enantiomer ratio `<= 0.015`, `max([H2O2]) <= 0.5 mM`, moiety conservation `< 1e-6 M`, and FCC sum-rule `1.0 ± 1e-2`; (2) `llm_judge`: evaluate whether the proposed enzyme-loading schedule and $\mathrm{H}_2\mathrm{O}_2$/O2-dosing strategy coherently address the identified rate-limiting and deactivation bottlenecks.

## Reference Data
- Held-out paper baselines and metrics: [references.md](../../reference_data/cascade_islatravir_9enzyme_retrosynthesis_ode/references.md)
