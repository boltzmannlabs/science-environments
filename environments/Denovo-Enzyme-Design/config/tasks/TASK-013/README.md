# Configurations: TASK-013

- **Manifest:** [TASK-013-denovo-nac-lef-md-screening.json](../../manifests/TASK-013-denovo-nac-lef-md-screening.json) (`size: M`, `verifier_type: hybrid_python_plus_judge`)
- **Launch Configs:** `01_gpt_6_1_sol_agent_alone.json`, `02_gpt_6_1_sol_assisted.json`, `03_hy4_flash_free_assisted.json`
- **Additional Planned Axes:** `reaction_geometry_profile` (`kemp_proton_transfer` vs `esterase_burgi_dunitz`); `md_sampling_protocol` (`3x50ns` vs `5x100ns`); `efield_probe_mode` (`bond_vector` vs `per_residue`).
