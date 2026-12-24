# Configurations: efr_retrobiocat_cascade_planning

- **Manifest:** [efr_retrobiocat_cascade_planning.json](../../manifests/efr_retrobiocat_cascade_planning.json) (`size: M`, `verifier_type: hybrid_python_plus_judge`)
- **Launch Configs:** `01_gpt_6_1_sol_agent_alone.json`, `02_gpt_6_1_sol_assisted.json`, `03_hy4_flash_free_assisted.json`
- **Additional Planned Axes:** `enzyme_panel` (`kred_ta_ired_ered_core` vs `full_retrobiocat_rules`); `pathway_scoring` (`default_precedent_complexity` vs `min_steps`); `hybrid_mode` (`biocatalytic_only` vs `chemoenzymatic_hybrid`).
