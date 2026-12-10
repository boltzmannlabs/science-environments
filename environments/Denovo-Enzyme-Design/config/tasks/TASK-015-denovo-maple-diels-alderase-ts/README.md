# Configurations: TASK-015

- **Manifest:** [TASK-015-denovo-maple-diels-alderase-ts.json](../../manifests/TASK-015-denovo-maple-diels-alderase-ts.json) (`size: M`, `verifier_type: hybrid_python_plus_judge`)
- **Launch Configs:** `01_gpt_6_1_sol_agent_alone.json`, `02_gpt_6_1_sol_assisted.json`, `03_hy4_flash_free_assisted.json`
- **Additional Planned Axes:** `mlff_backend` (`mace` vs `aimnet2` vs `uma`); `ts_search_protocol` (`autoneb_dimer` vs `lbfgs_scan_dimer`); `stereoisomer_path` (`endo` vs `exo`).
