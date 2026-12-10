# Configurations: efr_enzrank_nonnative_substrate_ranking

- **Manifest:** [efr_enzrank_nonnative_substrate_ranking.json](../../manifests/efr_enzrank_nonnative_substrate_ranking.json) (`size: S`, `verifier_type: deterministic_python`)
- **Launch Configs:** `01_gpt_6_1_sol_agent_alone.json`, `02_gpt_6_1_sol_assisted.json`, `03_hy4_flash_free_assisted.json`
- **Additional Planned Axes:** `eval_regime` (`brenda_10fold_cv` vs `blind_nonnative_p450`); `negative_sampling` (`scrambled_pairs` vs `tanimoto_hard_decoys`); `enzyme_scope` (`oxidoreductases_kred_p450` vs `all_brenda`).
