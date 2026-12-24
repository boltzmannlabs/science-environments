# Reference Data (Evaluator-Only): task_037_prosmith_multimodal_substrate_enzyme_inter

> **Isolation Notice:** Never expose this file to the tested agent during execution.

- **Source:** Kroll, A., Ranjan, S., & Lercher, M. J. (2024). *A multimodal Transformer Network for protein-small molecule interactions enhances predictions of enzyme-substrate pairs and $K_m$* (ProSmith). *PLOS Computational Biology*, 20(5), e1012100. DOI: [10.1371/journal.pcbi.1012100](https://doi.org/10.1371/journal.pcbi.1012100)
- **Target / Dataset:** ProSmith enzyme–substrate pair (ESP) and $K_m$ evaluation splits.
- **In Silico Metrics & Acceptance Thresholds:** - Enzyme–substrate pair classification AUROC $\ge 0.88$ and MCC $\ge 0.65$ on held-out test split; $K_m$ regression $R^2 \ge 0.50$.
