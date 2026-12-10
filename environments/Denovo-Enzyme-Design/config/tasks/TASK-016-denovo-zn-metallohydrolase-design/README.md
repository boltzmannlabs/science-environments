# Configurations: TASK-016

- **Manifest:** [TASK-016-denovo-zn-metallohydrolase-design.json](../../manifests/TASK-016-denovo-zn-metallohydrolase-design.json) (`size: L`, `verifier_type: hybrid_python_plus_judge`)
- **Launch Configs:** `01_gpt_6_1_sol_agent_alone.json`, `02_gpt_6_1_sol_assisted.json`, `03_hy4_flash_free_assisted.json`
- **Additional Planned Axes:** `backbone_generator` (`rfdiffusion2` vs `rfdiffusion3`); `metal_competition_filter` (`af2_placer_only` vs `af2_chai1_competition_placer`); `substrate_class` (`4mu_ester` vs `activated_amide`); `ligandmpnn_temperature` (`0.1` vs `0.2`).
