# Configurations: efr_easifa_mcsa_active_site_localization

- **Manifest:** [efr_easifa_mcsa_active_site_localization.json](../../manifests/efr_easifa_mcsa_active_site_localization.json) (`size: M`, `verifier_type: hybrid_python_plus_judge`)
- **Launch Configs:** `01_gpt_6_1_sol_agent_alone.json`, `02_gpt_6_1_sol_assisted.json`, `03_hy4_flash_free_assisted.json`
- **Additional Planned Axes:** `modality_ablation` (`plm_3d_rxn_cross_attn` vs `plm_only`); `structure_source` (`alphafold2` vs `esmfold`); `test_dataset` (`mcsa_curated` vs `swissprot_erxn_asa`).
