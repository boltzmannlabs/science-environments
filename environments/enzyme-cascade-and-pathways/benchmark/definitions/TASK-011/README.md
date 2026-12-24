# Benchmark Definition: thermo_cetch_co2_fixation_optmdf

- **Task:** `thermo_cetch_co2_fixation_optmdf` (`M`)
- **Verifier Type:** `hybrid_python_plus_judge`
- **Deterministic Check Spec:**
  `hybrid_python_plus_judge` — (1) `deterministic_python`: check cycle stoichiometry closure ($N v = 0$ for internal CoA-esters and cofactors), solve OptMDFpathway MILP/LP, assert `MDF >= 1.0 kJ/mol`, and verify shadow prices on bottleneck steps; (2) `llm_judge`: assess biochemical plausibility of the selected regeneration module and $\text{O}_2$-/side-reaction mitigation strategy.

## Reference Data
- Held-out paper baselines and metrics: [references.md](../../reference_data/thermo_cetch_co2_fixation_optmdf/references.md)
