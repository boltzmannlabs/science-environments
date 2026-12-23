# Configurations: efr_reactzyme_time_and_enzyme_ood

- **Manifest:** [efr_reactzyme_time_and_enzyme_ood.json](../../manifests/efr_reactzyme_time_and_enzyme_ood.json) (`size: S`, `verifier_type: deterministic_python`)
- **Launch Configs:** `01_gpt_6_1_sol_agent_alone.json`, `02_gpt_6_1_sol_assisted.json`, `03_hy4_flash_free_assisted.json`
- **Additional Planned Axes:** `split_type` (`time_split` vs `enzyme_similarity_ood`); `direction` (`enzyme_to_reaction` vs `reaction_to_enzyme`); `encoder_pair` (`esm2_unimol` vs `saprot_mat2d`).
