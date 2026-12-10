# Reference Data (Evaluator-Only): task_007_catpred_metric_out_of_distribution_general

> **Isolation Notice:** Never expose this file to the tested agent during execution.

- **Source:** Boorla, V. S. & Maranas, C. D. (2025). *CatPred: a comprehensive framework for deep learning in vitro enzyme kinetic parameters*. *Nature Communications*, 16. DOI: [10.1038/s41467-025-57215-9](https://doi.org/10.1038/s41467-025-57215-9)
- **Target / Dataset:** CatPred-DB $k_{\text{cat}}$ benchmark (~23k curated BRENDA/SABIO-RK entries); OOD low-sequence-identity test split.
- **In Silico Metrics & Acceptance Thresholds:** - Test-set $\log_{10}(k_{\text{cat}})$ Pearson $R^2 \ge 0.58$ (paper OOD/eval reference $R^2 \approx 0.608$).
