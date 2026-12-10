# Reference Data (Evaluator-Only): task_038_esp_generalist_enzyme_substrate_pair_predi

> **Isolation Notice:** Never expose this file to the tested agent during execution.

- **Source:** Kroll, A., Ranjan, S., Engqvist, M. K. M., & Lercher, M. J. (2023). *A general model to predict small molecule substrates of enzymes based on machine and deep learning* (ESP). *Nature Communications*, 14, 2787. DOI: [10.1038/s41467-023-38347-2](https://doi.org/10.1038/s41467-023-38347-2)
- **Target / Dataset:** ESP GO-curated enzyme–substrate pair test set (0–40% sequence identity bin).
- **In Silico Metrics & Acceptance Thresholds:** - Classification accuracy $\ge 0.82$ and AUROC $\ge 0.88$ across the 0–40% sequence identity bin; decoy substrates generated via structural similarity (Tanimoto) are ranked below true substrates in $\ge 85\%$ of enzyme queries.
