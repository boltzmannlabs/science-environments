# Configurations: efr_care_creep_reaction_to_ec

- **Manifest:** [efr_care_creep_reaction_to_ec.json](../../manifests/efr_care_creep_reaction_to_ec.json) (`size: M`, `verifier_type: hybrid_python_plus_judge`)
- **Launch Configs:** `01_gpt_6_1_sol_agent_alone.json`, `02_gpt_6_1_sol_assisted.json`, `03_hy4_flash_free_assisted.json`
- **Additional Planned Axes:** `reaction_encoder` (`rxnfp` vs `drfp_transformer`); `evaluation_split` (`unseen_reaction` vs `lt30_seq_id`); `candidate_pool` (`all_ecs` vs `ec_l1_filtered`).
