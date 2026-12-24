# Configurations: efr_graphec_active_site_and_ec

- **Manifest:** [efr_graphec_active_site_and_ec.json](../../manifests/efr_graphec_active_site_and_ec.json) (`size: S`, `verifier_type: deterministic_python`)
- **Launch Configs:** `01_gpt_6_1_sol_agent_alone.json`, `02_gpt_6_1_sol_assisted.json`, `03_hy4_flash_free_assisted.json`
- **Additional Planned Axes:** `structure_backbone` (`esmfold` vs `alphafold2`); `prediction_head` (`graphec_as_residue` vs `graphec_ec_joint`); `graph_radius` (`8A` vs `12A`).
