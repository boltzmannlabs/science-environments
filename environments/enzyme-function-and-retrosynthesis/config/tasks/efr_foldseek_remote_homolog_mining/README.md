# Configurations: efr_foldseek_remote_homolog_mining

- **Manifest:** [efr_foldseek_remote_homolog_mining.json](../../manifests/efr_foldseek_remote_homolog_mining.json) (`size: M`, `verifier_type: hybrid_python_plus_judge`)
- **Launch Configs:** `01_gpt_6_1_sol_agent_alone.json`, `02_gpt_6_1_sol_assisted.json`, `03_hy4_flash_free_assisted.json`
- **Additional Planned Axes:** `alignment_mode` (`3di_aa_fast` vs `foldseek_tmalign`); `tm_threshold` (`0.40` vs `0.50`); `target_database` (`pdb_catalytic` vs `afdb_swissprot`).
