# Configurations: TASK-010

- **Manifest:** [TASK-010-denovo-esm3-petase-scaffolding.json](../../manifests/TASK-010-denovo-esm3-petase-scaffolding.json) (`size: S`, `verifier_type: deterministic_python`)
- **Launch Configs:** `01_gpt_6_1_sol_agent_alone.json`, `02_gpt_6_1_sol_assisted.json`, `03_hy4_flash_free_assisted.json`
- **Additional Planned Axes:** `prompt_modality` (`structure_coords_only` vs `structure_plus_ec_function_tokens`); `sampling_temperature_and_steps`; `novelty_constraint` (`unconstrained` vs `<60%_seqid`).
