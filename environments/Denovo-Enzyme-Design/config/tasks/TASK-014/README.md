# Configurations: TASK-014

- **Manifest:** [TASK-014-denovo-enerzyme-sam-mtase-barrier.json](../../manifests/TASK-014-denovo-enerzyme-sam-mtase-barrier.json) (`size: M`, `verifier_type: deterministic_python`)
- **Launch Configs:** `01_gpt_6_1_sol_agent_alone.json`, `02_gpt_6_1_sol_assisted.json`, `03_hy4_flash_free_assisted.json`
- **Additional Planned Axes:** `nnp_architecture` (`mace_electrostatic` vs `spookynet_electrostatic`); `cluster_truncation_radius` (`~250_atoms` vs `545_atoms`); `path_search_method` (`flexible_scan` vs `climbing_image_neb`).
