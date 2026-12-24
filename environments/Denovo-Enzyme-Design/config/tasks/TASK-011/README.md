# Configurations: TASK-011

- **Manifest:** [TASK-011-denovo-placer-ensemble-preorganization.json](../../manifests/TASK-011-denovo-placer-ensemble-preorganization.json) (`size: S`, `verifier_type: deterministic_python`)
- **Launch Configs:** `01_gpt_6_1_sol_agent_alone.json`, `02_gpt_6_1_sol_assisted.json`, `03_hy4_flash_free_assisted.json`
- **Additional Planned Axes:** `ensemble_sample_size` (`50` vs `200`); `state_coverage` (`apo_plus_substrate` vs `multi_intermediate`); `selection_quantile` (`top_2pct` vs `median_prmsd`).
