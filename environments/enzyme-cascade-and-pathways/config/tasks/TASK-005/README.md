# Configurations: cascade_molnupiravir_rk_kinase_ode

- **Manifest:** [cascade_molnupiravir_rk_kinase_ode.json](../../manifests/cascade_molnupiravir_rk_kinase_ode.json) (`size: S`, `verifier_type: deterministic_python`)
- **Launch Configs:** `01_gpt_6_1_sol_agent_alone.json`, `02_gpt_6_1_sol_assisted.json`, `03_hy4_flash_free_assisted.json`
- **Additional Planned Axes:** `atp_recycling_mode` (`acetate_kinase_acetyl_P` vs `pyruvate_oxidase_O2`); `initial_substrate_mM` (`100` vs `250`); `cofactor_loading_mol_pct` (`1` vs `5`).
