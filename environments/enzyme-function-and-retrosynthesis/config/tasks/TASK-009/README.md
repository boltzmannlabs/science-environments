# Configurations: efr_ecreact_forward_ec_prediction

- **Manifest:** [efr_ecreact_forward_ec_prediction.json](../../manifests/efr_ecreact_forward_ec_prediction.json) (`size: S`, `verifier_type: deterministic_python`)
- **Launch Configs:** `01_gpt_6_1_sol_agent_alone.json`, `02_gpt_6_1_sol_assisted.json`, `03_hy4_flash_free_assisted.json`
- **Additional Planned Axes:** `ec_token_depth` (`4digit_ec` vs `3digit_ec` vs `unconditioned`); `beam_width` (`5` vs `10`); `pretraining` (`uspto_transfer` vs `ecreact_scratch`).
