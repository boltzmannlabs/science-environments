# Configurations: TASK-012

- **Manifest:** [TASK-012-denovo-enzycontrol-substrate-backbone.json](../../manifests/TASK-012-denovo-enzycontrol-substrate-backbone.json) (`size: M`, `verifier_type: hybrid_python_plus_judge`)
- **Launch Configs:** `01_gpt_6_1_sol_agent_alone.json`, `02_gpt_6_1_sol_assisted.json`, `03_hy4_flash_free_assisted.json`
- **Additional Planned Axes:** `conditioning_inputs` (`motif_plus_substrate` vs `motif_only`); `evaluation_split` (`enzybind` vs `enzybench_zero_shot`); `inverse_folding_oracle` (`proteinmpnn` vs `ligandmpnn`).
