# Configurations: efr_deepec_proteinfer_ec_bench

- **Manifest:** [efr_deepec_proteinfer_ec_bench.json](../../manifests/efr_deepec_proteinfer_ec_bench.json) (`size: S`, `verifier_type: deterministic_python`)
- **Launch Configs:** `01_gpt_6_1_sol_agent_alone.json`, `02_gpt_6_1_sol_assisted.json`, `03_hy4_flash_free_assisted.json`
- **Additional Planned Axes:** `architecture` (`deepec_transformer` vs `proteinfer_cnn`); `threshold_mode` (`global_tau` vs `per_ec_tau`); `benchmark_split` (`price_149` vs `new_392`).
