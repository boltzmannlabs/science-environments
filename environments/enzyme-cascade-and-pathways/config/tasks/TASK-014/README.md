# Configurations: thermo_ipdo_synthetic_pathway_mdf

- **Manifest:** [thermo_ipdo_synthetic_pathway_mdf.json](../../manifests/thermo_ipdo_synthetic_pathway_mdf.json) (`size: S`, `verifier_type: deterministic_python`)
- **Launch Configs:** `01_gpt_6_1_sol_agent_alone.json`, `02_gpt_6_1_sol_assisted.json`, `03_hy4_flash_free_assisted.json`
- **Additional Planned Axes:** `concentration_bounds` (`standard_1uM_10mM` vs `tight_10uM_5mM`); `nadph_nadh_ratio` (`physiological_10:1` vs `unity_1:1`); `ph_value` (`7.0` vs `7.5`).
