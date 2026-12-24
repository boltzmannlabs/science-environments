# Reference Data (Evaluator-Only): TASK-010

> **Isolation Notice:** Never expose this file to the tested agent during execution.

- **Source:** - Notin et al. (2023), *ProteinGym*, NeurIPS 2023. DOI: [`10.52202/075280-2810`](https://doi.org/10.52202/075280-2810)
- **Target / Dataset:** `KKA2_KLEPN_Melnikov_2014` (*Klebsiella pneumoniae* aminoglycoside 3'-phosphotransferase IIa) — ProteinGym 5-fold `contiguous` and `modulo` splits (testing positional generalization across kinase subdomains).
- **In Silico Metrics & Acceptance Thresholds:** - Mean Spearman $\rho$ (`modulo` 5-fold) $\ge 0.68$
