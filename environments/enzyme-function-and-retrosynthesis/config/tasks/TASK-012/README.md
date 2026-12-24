# Configurations: efr_enzymemap_balanced_atom_mapping

- **Manifest:** [efr_enzymemap_balanced_atom_mapping.json](../../manifests/efr_enzymemap_balanced_atom_mapping.json) (`size: S`, `verifier_type: deterministic_python`)
- **Launch Configs:** `01_gpt_6_1_sol_agent_alone.json`, `02_gpt_6_1_sol_assisted.json`, `03_hy4_flash_free_assisted.json`
- **Additional Planned Axes:** `cofactor_mode` (`explicit_balanced_cofactors` vs `main_pair_only`); `ec_subset` (`ec1_oxidoreductases` vs `ec2_transferases` vs `all`); `mapper_backend` (`rxnmapper` vs `graph_atom_mapper`).
