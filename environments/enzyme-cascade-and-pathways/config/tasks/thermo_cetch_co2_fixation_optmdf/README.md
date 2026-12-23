# Configurations: thermo_cetch_co2_fixation_optmdf

- **Manifest:** [thermo_cetch_co2_fixation_optmdf.json](../../manifests/thermo_cetch_co2_fixation_optmdf.json) (`size: M`, `verifier_type: hybrid_python_plus_judge`)
- **Launch Configs:** `01_gpt_6_1_sol_agent_alone.json`, `02_gpt_6_1_sol_assisted.json`, `03_hy4_flash_free_assisted.json`
- **Additional Planned Axes:** `bicarbonate_mM` (`5` vs `50`); `carboxylase_module` (`baseline_ccr_mcr` vs `glycolyl_coa_carboxylase`); `atp_regeneration` (`polyP_PPK` vs `creatine_kinase`).
