# Configurations: efr_bionavinp_multistep_np_retrosynthesis

- **Manifest:** [efr_bionavinp_multistep_np_retrosynthesis.json](../../manifests/efr_bionavinp_multistep_np_retrosynthesis.json) (`size: M`, `verifier_type: hybrid_python_plus_judge`)
- **Launch Configs:** `01_gpt_6_1_sol_agent_alone.json`, `02_gpt_6_1_sol_assisted.json`, `03_hy4_flash_free_assisted.json`
- **Additional Planned Axes:** `building_block_constraint` (`standard_unconstrained` vs `user_defined_udb`); `search_strategy` (`retro_star_mcts` vs `beam_search`); `max_depth` (`5` vs `10`).
