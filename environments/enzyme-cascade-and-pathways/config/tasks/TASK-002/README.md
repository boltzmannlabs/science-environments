# Configurations: cascade_cellobiose_phosphorylase_moo

- **Manifest:** [cascade_cellobiose_phosphorylase_moo.json](../../manifests/cascade_cellobiose_phosphorylase_moo.json) (`size: M`, `verifier_type: deterministic_python`)
- **Launch Configs:** `01_gpt_6_1_sol_agent_alone.json`, `02_gpt_6_1_sol_assisted.json`, `03_hy4_flash_free_assisted.json`
- **Additional Planned Axes:** `phosphate_shuttle_mol_pct` (`10` vs `27`); `viscosity_coupling` (`enabled` vs `inviscid_baseline`); `initial_glucose_mM` (`300` vs `600`).
