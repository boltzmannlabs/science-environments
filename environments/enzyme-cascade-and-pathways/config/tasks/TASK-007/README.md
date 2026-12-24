# Configurations: ecgem_enkie_catpred_kcat_imputation

- **Manifest:** [ecgem_enkie_catpred_kcat_imputation.json](../../manifests/ecgem_enkie_catpred_kcat_imputation.json) (`size: S`, `verifier_type: deterministic_python`)
- **Launch Configs:** `01_gpt_6_1_sol_agent_alone.json`, `02_gpt_6_1_sol_assisted.json`, `03_hy4_flash_free_assisted.json`
- **Additional Planned Axes:** `target_gem` (`iML1515_Ecoli` vs `Yeast8_Scerevisiae`); `uncertainty_quantile` (`median_p50` vs `conservative_p25`); `parameter_scope` (`kcat_only` vs `kcat_Km_Ki`).
