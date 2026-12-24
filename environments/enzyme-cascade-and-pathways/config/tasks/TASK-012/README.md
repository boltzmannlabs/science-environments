# Configurations: thermo_eg_assimilation_mdf_ecm

- **Manifest:** [thermo_eg_assimilation_mdf_ecm.json](../../manifests/thermo_eg_assimilation_mdf_ecm.json) (`size: M`, `verifier_type: deterministic_python`)
- **Launch Configs:** `01_gpt_6_1_sol_agent_alone.json`, `02_gpt_6_1_sol_assisted.json`, `03_hy4_flash_free_assisted.json`
- **Additional Planned Axes:** `kcat_assumption` (`literature_specific` vs `uniform_median_kcat`); `eg_feed_mM` (`1.0` vs `50.0`); `target_product` (`acetyl_coa` vs `muconic_acid`).
