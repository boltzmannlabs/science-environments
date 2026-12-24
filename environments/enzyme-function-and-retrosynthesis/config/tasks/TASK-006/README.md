# Configurations: efr_clean_promiscuous_halogenase_oxidoreductase

- **Manifest:** [efr_clean_promiscuous_halogenase_oxidoreductase.json](../../manifests/efr_clean_promiscuous_halogenase_oxidoreductase.json) (`size: S`, `verifier_type: deterministic_python`)
- **Launch Configs:** `01_gpt_6_1_sol_agent_alone.json`, `02_gpt_6_1_sol_assisted.json`, `03_hy4_flash_free_assisted.json`
- **Additional Planned Axes:** `target_enzyme_class` (`halogenases` vs `promiscuous_oxidoreductases`); `multi_label_threshold` (`max_sep_adaptive` vs `p_value_0.01`); `decoy_ratio` (`1:1` vs `1:5`).
