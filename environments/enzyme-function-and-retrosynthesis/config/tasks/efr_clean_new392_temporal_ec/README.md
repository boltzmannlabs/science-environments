# Configurations: efr_clean_new392_temporal_ec

- **Manifest:** [efr_clean_new392_temporal_ec.json](../../manifests/efr_clean_new392_temporal_ec.json) (`size: S`, `verifier_type: deterministic_python`)
- **Launch Configs:** `01_gpt_6_1_sol_agent_alone.json`, `02_gpt_6_1_sol_assisted.json`, `03_hy4_flash_free_assisted.json`
- **Additional Planned Axes:** `ec_granularity` (`4digit_full` vs `3digit_subclass`); `threshold_calibration` (`max_separation` vs `top1_nearest`); `plm_backbone` (`esm1b` vs `esm2_3b`).
