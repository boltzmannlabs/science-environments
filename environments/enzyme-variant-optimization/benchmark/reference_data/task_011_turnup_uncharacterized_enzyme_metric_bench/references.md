# Reference Data (Evaluator-Only): task_011_turnup_uncharacterized_enzyme_metric_bench

> **Isolation Notice:** Never expose this file to the tested agent during execution.

- **Source:** Kroll, A., Rousset, Y., Hu, X.-P., Liebrand, N. A., & Lercher, M. J. (2023). *Turnover number predictions for kinetically uncharacterized enzymes using machine and deep learning*. *Nature Communications*, 14, 4139. DOI: [10.1038/s41467-023-39840-4](https://doi.org/10.1038/s41467-023-39840-4)
- **Target / Dataset:** TurNuP reaction-fingerprint + ESM-1b $k_{\text{cat}}$ test split (kinetically uncharacterized enzyme–reaction pairs).
- **In Silico Metrics & Acceptance Thresholds:** - Geometric mean fold error (GMFE) $\le 3.5$ or $\log_{10}(k_{\text{cat}})$ $R^2 \ge 0.40$ on low-identity test split; valid reaction SMILES (reactants `>>` products) for 100% of rows.
