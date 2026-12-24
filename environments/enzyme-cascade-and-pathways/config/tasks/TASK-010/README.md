# Configurations: ecgem_pputida_co_utilization_pyruvate

- **Manifest:** [ecgem_pputida_co_utilization_pyruvate.json](../../manifests/ecgem_pputida_co_utilization_pyruvate.json) (`size: M`, `verifier_type: hybrid_python_plus_judge`)
- **Launch Configs:** `01_gpt_6_1_sol_agent_alone.json`, `02_gpt_6_1_sol_assisted.json`, `03_hy4_flash_free_assisted.json`
- **Additional Planned Axes:** `substrate_regime` (`glucose_only` vs `glucose_plus_cellobiose`); `cellobiose_cleavage_mode` (`hydrolytic_bgl` vs `phosphorolytic_cbp`); `proteome_budget_fraction` (`nominal` vs `stress_85pct`).
