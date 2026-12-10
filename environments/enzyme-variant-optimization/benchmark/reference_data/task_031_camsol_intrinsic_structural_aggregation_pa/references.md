# Reference Data (Evaluator-Only): task_031_camsol_intrinsic_structural_aggregation_pa

> **Isolation Notice:** Never expose this file to the tested agent during execution.

- **Source:** Sormanni, P., Aprile, F. A., & Vendruscolo, M. (2015). *The CamSol method of rational design of protein mutants with enhanced solubility*. *J. Mol. Biol.*, 427(2), 478–490. DOI: [10.1016/j.jmb.2014.09.026](https://doi.org/10.1016/j.jmb.2014.09.026)
- **Target / Dataset:** Target enzyme 3D structure (e.g., `5XJH` or `4EB0`) with surface-exposed hydrophobic aggregation patches.
- **In Silico Metrics & Acceptance Thresholds:** - Identify surface-exposed hydrophobic patches (CamSol structural score $< -1.0$ and $\text{SASA} > 30\%$); design $\ge 3$ variants that raise local patch CamSol score to $\ge 0.0$ and overall CamSol intrinsic score by $\ge +0.10$ with FoldX $\Delta\Delta G \le +0.5\text{ kcal/mol}$.
