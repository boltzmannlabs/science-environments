# Reference Data (Evaluator-Only): task_008_catpred_metric_metric_uncertainty_calibrat

> **Isolation Notice:** Never expose this file to the tested agent during execution.

- **Source:** Boorla, V. S. & Maranas, C. D. (2025). *Nature Communications*. DOI: [10.1038/s41467-025-57215-9](https://doi.org/10.1038/s41467-025-57215-9)
- **Target / Dataset:** CatPred-DB $K_m$ (~41k entries) and $K_i$ (~12k entries) splits.
- **In Silico Metrics & Acceptance Thresholds:** - $\log_{10}(K_m)$ and $\log_{10}(K_i)$ RMSE $\le 0.85$ on held-out split; top-quartile lowest-uncertainty subset achieves $\ge 15\%$ lower RMSE than full test set.
