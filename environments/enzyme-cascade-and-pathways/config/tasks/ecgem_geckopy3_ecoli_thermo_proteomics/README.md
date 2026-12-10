# Configurations: ecgem_geckopy3_ecoli_thermo_proteomics

- **Manifest:** [ecgem_geckopy3_ecoli_thermo_proteomics.json](../../manifests/ecgem_geckopy3_ecoli_thermo_proteomics.json) (`size: M`, `verifier_type: deterministic_python`)
- **Launch Configs:** `01_gpt_6_1_sol_agent_alone.json`, `02_gpt_6_1_sol_assisted.json`, `03_hy4_flash_free_assisted.json`
- **Additional Planned Axes:** `carbon_source` (`glucose` vs `glycerol` vs `acetate`); `relaxation_objective` (`L1_min_magnitude` vs `MILP_min_cardinality`); `thermo_constraints` (`enabled_pytfa` vs `enzyme_only`).
