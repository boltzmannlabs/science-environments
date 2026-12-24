# Reference Data (Evaluator-Only): task_042_icase_metric_pareto_front_optimization

> **Isolation Notice:** Never expose this file to the tested agent during execution.

- **Source:** Zheng, N., Cai, Y., Zhang, Z. et al. (2025). *Tailoring industrial enzymes for thermostability and activity evolution by the machine learning-based iCASE strategy*. *Nature Communications*, 16, 604. DOI: [10.1038/s41467-025-55944-5](https://doi.org/10.1038/s41467-025-55944-5)
- **Target / Dataset:** Industrial hydrolase/dehydrogenase (e.g., `5XJH` or `4EB0` + substrate SMILES) optimizing simultaneous stability ($\Delta\Delta G$ / $\Delta T_m$) and catalytic turnover ($k_{\text{cat}}$).
- **In Silico Metrics & Acceptance Thresholds:** - Generate $\ge 100$ candidate variants; extract the non-dominated Pareto front (at least 5 Pareto-optimal variants) where every Pareto member satisfies BOTH $\Delta\Delta G \le -1.5\text{ kcal/mol}$ (or $\Delta T_{\text{opt}} \ge +5^\circ\text{C}$) AND CatPred/UniKP $\Delta\log_{10}(k_{\text{cat}}) \ge +0.15$ with 100% catalytic triad conservation.
