# Configurations: efr_care_ood_identity_classification

- **Manifest:** [efr_care_ood_identity_classification.json](../../manifests/efr_care_ood_identity_classification.json) (`size: S`, `verifier_type: deterministic_python`)
- **Launch Configs:** `01_gpt_6_1_sol_agent_alone.json`, `02_gpt_6_1_sol_assisted.json`, `03_hy4_flash_free_assisted.json`
- **Additional Planned Axes:** `identity_split` (`lt_30_pct` vs `30_to_50_pct` vs `promiscuous`); `method_family` (`contrastive_plm` vs `blastp_baseline`); `ec_depth` (`L4_full` vs `L3_subclass`).
