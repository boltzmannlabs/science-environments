# Configurations: TASK-017

- **Manifest:** [TASK-017-denovo-cofactor-free-luciferase-design.json](../../manifests/TASK-017-denovo-cofactor-free-luciferase-design.json) (`size: L`, `verifier_type: hybrid_python_plus_judge`)
- **Launch Configs:** `01_gpt_6_1_sol_agent_alone.json`, `02_gpt_6_1_sol_assisted.json`, `03_hy4_flash_free_assisted.json`
- **Additional Planned Axes:** `scaffold_architecture` (`ntf2_hallucination` vs `boltzgen_all_atom`); `cofold_affinity_oracle` (`af2_rosetta` vs `boltz2_affinity`); `pocket_polarity_constraint` (`strict_arg_hbond` vs `general_polar`).
