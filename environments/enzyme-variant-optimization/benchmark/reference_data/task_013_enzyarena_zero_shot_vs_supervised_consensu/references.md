# Reference Data (Evaluator-Only): task_013_enzyarena_zero_shot_vs_supervised_consensu

> **Isolation Notice:** Never expose this file to the tested agent during execution.

- **Source:** Zeng, Z. et al. (2026). *J. Chem. Inf. Model.* DOI: [10.1021/acs.jcim.6c01200](https://doi.org/10.1021/acs.jcim.6c01200)
- **Target / Dataset:** EnzyArena literature-derived mutagenesis datasets contrasting zero-shot PLMs (e.g., ESM-1v/ESM-2) vs. supervised kinetic predictors + consensus ensembling.
- **In Silico Metrics & Acceptance Thresholds:** - Zero-shot consensus ensemble outperforms the best single supervised kinetic model on out-of-distribution mutagenesis Spearman $\rho$ by $\ge +0.05$ and improves beneficial-mutant precision@10 by $\ge +10\%$.
