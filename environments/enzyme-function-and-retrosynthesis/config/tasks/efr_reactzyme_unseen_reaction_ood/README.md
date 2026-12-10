# Configurations: efr_reactzyme_unseen_reaction_ood

- **Manifest:** [efr_reactzyme_unseen_reaction_ood.json](../../manifests/efr_reactzyme_unseen_reaction_ood.json) (`size: M`, `verifier_type: hybrid_python_plus_judge`)
- **Launch Configs:** `01_gpt_6_1_sol_agent_alone.json`, `02_gpt_6_1_sol_assisted.json`, `03_hy4_flash_free_assisted.json`
- **Additional Planned Axes:** `reaction_encoder` (`mat_2d` vs `unimol_3d` vs `drfp`); `protein_encoder` (`esm2_650m` vs `saprot`); `negative_sampling` (`in_batch` vs `hard_ec_negatives`).
