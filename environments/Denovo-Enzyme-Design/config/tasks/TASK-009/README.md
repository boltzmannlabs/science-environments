# Configurations: TASK-009

- **Manifest:** [TASK-009-denovo-motifbench-30-scaffolding.json](../../manifests/TASK-009-denovo-motifbench-30-scaffolding.json) (`size: S`, `verifier_type: deterministic_python`)
- **Launch Configs:** `01_gpt_6_1_sol_agent_alone.json`, `02_gpt_6_1_sol_assisted.json`, `03_hy4_flash_free_assisted.json`
- **Additional Planned Axes:** `conditioning_mode` (`sidechain_and_crop_conditioned` vs `backbone_only`); `generator_family` (`protpardelle_1c` vs `frameflow`); `novelty_clustering` (`foldseek_cluster_default` vs `strict_tm_novelty_gate`).
