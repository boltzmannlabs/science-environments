# Reference Data (Evaluator-Only): task_010_unikp_unified_metric_metric_mutation_scori

> **Isolation Notice:** Never expose this file to the tested agent during execution.

- **Source:** Yu, H., Deng, H., He, J. et al. (2023). *UniKP: a unified framework for the prediction of enzyme kinetic parameters*. *Nature Communications*, 14, 8211. DOI: [10.1038/s41467-023-44113-1](https://doi.org/10.1038/s41467-023-44113-1)
- **Target / Dataset:** UniKP wild-type & mutant $k_{\text{cat}}$/$K_m$ evaluation set (e.g., tyrosine ammonia lyase / PET-degrading or model hydrolase variants).
- **In Silico Metrics & Acceptance Thresholds:** - Mutant vs. wild-type $\Delta \log_{10}(k_{\text{cat}})$ Pearson $r \ge 0.50$; predicted $k_{\text{cat}}/K_m$ fold-change $\ge 2.0\times$ for top-3 single/double mutants.
