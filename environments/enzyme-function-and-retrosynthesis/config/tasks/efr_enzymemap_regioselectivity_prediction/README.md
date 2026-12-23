# Configurations: efr_enzymemap_regioselectivity_prediction

- **Manifest:** [efr_enzymemap_regioselectivity_prediction.json](../../manifests/efr_enzymemap_regioselectivity_prediction.json) (`size: S`, `verifier_type: deterministic_python`)
- **Launch Configs:** `01_gpt_6_1_sol_agent_alone.json`, `02_gpt_6_1_sol_assisted.json`, `03_hy4_flash_free_assisted.json`
- **Additional Planned Axes:** `training_corpus` (`enzymemap` vs `rhea_baseline`); `model_type` (`cgr_chemprop` vs `morgan_rf`); `reaction_subset` (`hydroxylation_ec1_14` vs `all_regioselective`).
