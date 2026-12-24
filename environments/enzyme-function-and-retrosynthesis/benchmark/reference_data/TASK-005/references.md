# Reference Data (Evaluator-Only): efr_clean_price149_ec_annotation

> **Isolation Notice:** Never expose this file to the tested agent during execution.

- **Source:** Yu, T., Cui, H., Li, J. C., Luo, Y., Jiang, G., & Zhao, H. (2023), *"Enzyme function prediction using contrastive learning"*, *Science*, 379(6639), 1358–1363, DOI: [`10.1126/science.adf2465`](https://doi.org/10.1126/science.adf2465).
- **Target / Dataset:** See task specification
- **In Silico Metrics & Acceptance Thresholds:** Multi-label Precision `>= 0.58`, Recall `>= 0.46`, Weighted/Macro F1 `>= 0.49` (CLEAN baseline `F1 ≈ 0.495`, substantially above DeepEC `~0.23` and ProteInfer `~0.166–0.31`), and AUPRC `>= 0.55`.
