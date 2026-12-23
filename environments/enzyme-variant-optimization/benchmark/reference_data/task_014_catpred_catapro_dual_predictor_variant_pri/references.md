# Reference Data (Evaluator-Only): task_014_catpred_catapro_dual_predictor_variant_pri

> **Isolation Notice:** Never expose this file to the tested agent during execution.

- **Source:** Boorla & Maranas (2025), DOI: [10.1038/s41467-025-57215-9](https://doi.org/10.1038/s41467-025-57215-9); CataPro (2025), DOI: [10.1038/s41467-025-58038-4](https://doi.org/10.1038/s41467-025-58038-4)
- **Target / Dataset:** End-to-end variant generation & dual-predictor kinetic prioritization on a benchmark enzyme (e.g., SsCSO or BRENDA-anchored hydrolase) with active-site preservation.
- **In Silico Metrics & Acceptance Thresholds:** - Generate $\ge 50$ valid non-wild-type variants (1–3 mutations); shortlist top 8 where BOTH CatPred $\Delta\log_{10}(k_{\text{cat}}) \ge +0.20$ (with $\sigma_{\text{CatPred}} \le$ median) AND CataPro $\Delta\log_{10}(k_{\text{cat}}/K_m) \ge +0.25$.
