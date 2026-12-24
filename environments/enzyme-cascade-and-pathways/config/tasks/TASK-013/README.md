# Configurations: thermo_equilibrator3_mdf_central_carbon

- **Manifest:** [thermo_equilibrator3_mdf_central_carbon.json](../../manifests/thermo_equilibrator3_mdf_central_carbon.json) (`size: S`, `verifier_type: deterministic_python`)
- **Launch Configs:** `01_gpt_6_1_sol_agent_alone.json`, `02_gpt_6_1_sol_assisted.json`, `03_hy4_flash_free_assisted.json`
- **Additional Planned Axes:** `ph_value` (`6.5` vs `7.5` vs `8.0`); `pmg_value` (`2.0` vs `3.0` vs `4.0`); `pathway_choice` (`EMP_glycolysis` vs `ED_pathway`).
