# Reference Data (Evaluator-Only): task_019_prothermdb_fireprotdb_metric_metric_calibr

> **Isolation Notice:** Never expose this file to the tested agent during execution.

- **Source:** Nikam, R. et al. (2021). *ProThermDB*. *Nucleic Acids Research*, 49(D1). DOI: [10.1093/nar/gkaa1035](https://doi.org/10.1093/nar/gkaa1035); Stourac, J. et al. (2021). *FireProtDB*. *Nucleic Acids Research*, 49(D1). DOI: [10.1093/nar/gkaa981](https://doi.org/10.1093/nar/gkaa981)
- **Target / Dataset:** Deduplicated single-point enzyme mutation subset from ProThermDB + FireProtDB (with experimental $\Delta\Delta G$ and $\Delta T_m$).
- **In Silico Metrics & Acceptance Thresholds:** - Direct vs. inverse-mutation antisymmetry error $|\Delta\Delta G_{A\to B} + \Delta\Delta G_{B\to A}| \le 0.5\text{ kcal/mol}$ (median); Spearman $\rho \ge 0.55$ against experimental $\Delta T_m$.
