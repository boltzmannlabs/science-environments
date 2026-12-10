# Configurations: efr_ecreact_single_step_retro_roundtrip

- **Manifest:** [efr_ecreact_single_step_retro_roundtrip.json](../../manifests/efr_ecreact_single_step_retro_roundtrip.json) (`size: S`, `verifier_type: deterministic_python`)
- **Launch Configs:** `01_gpt_6_1_sol_agent_alone.json`, `02_gpt_6_1_sol_assisted.json`, `03_hy4_flash_free_assisted.json`
- **Additional Planned Axes:** `ec_token_granularity` (`full_4digit_ec` vs `ec_class_1_to_6`); `roundtrip_oracle` (`ecreact_forward_transformer` vs `template_forward_check`); `beam_size` (`5` vs `10`).
