# Configurations: efr_clean_price149_ec_annotation

- **Manifest:** [efr_clean_price149_ec_annotation.json](../../manifests/efr_clean_price149_ec_annotation.json) (`size: S`, `verifier_type: deterministic_python`)
- **Launch Configs:** `01_gpt_6_1_sol_agent_alone.json`, `02_gpt_6_1_sol_assisted.json`, `03_hy4_flash_free_assisted.json`
- **Additional Planned Axes:** `distance_metric` (`mahalanobis_euclidean` vs `cosine`); `selection_rule` (`max_separation` vs `p_value_0.05`); `plm_backbone` (`esm1b_650m` vs `esm2_650m`).
