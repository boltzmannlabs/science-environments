# Configurations: TASK-008

- **Manifest:** [TASK-008-denovo-ame-motif-scaffolding.json](../../manifests/TASK-008-denovo-ame-motif-scaffolding.json) (`size: S`, `verifier_type: deterministic_python`)
- **Launch Configs:** `01_gpt_6_1_sol_agent_alone.json`, `02_gpt_6_1_sol_assisted.json`, `03_hy4_flash_free_assisted.json`
- **Additional Planned Axes:** `motif_representation` (`atomized_unindexed` vs `residue_indexed`); `ligandmpnn_seqs_per_backbone` (`8` vs `16`); `oracle_predictor` (`chai1` vs `boltz2`); `ec_subset_difficulty` (`all_41_mcsa` vs `hard_25_subset`).
