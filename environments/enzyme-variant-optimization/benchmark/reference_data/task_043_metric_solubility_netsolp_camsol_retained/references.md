# Reference Data (Evaluator-Only): task_043_metric_solubility_netsolp_camsol_retained

> **Isolation Notice:** Never expose this file to the tested agent during execution.

- **Source:** Thumuluri et al. (2022), DOI: [10.1093/bioinformatics/btab801](https://doi.org/10.1093/bioinformatics/btab801); Sormanni et al. (2015), DOI: [10.1016/j.jmb.2014.09.026](https://doi.org/10.1016/j.jmb.2014.09.026); Olsson et al. (2011), DOI: [10.1021/ct100578z](https://doi.org/10.1021/ct100578z)
- **Target / Dataset:** Aggregation-prone enzyme requiring surface solubilization without perturbing active-site electrostatics or turnover.
- **In Silico Metrics & Acceptance Thresholds:** - Top-5 variants achieve NetSolP $\Delta\text{solubility} \ge +0.15$ AND CamSol $\Delta\text{score} \ge +0.10$, while constraining catalytic residue $|\Delta\text{p}K_a| \le 0.25$ units (PROPKA3) and $|\Delta\log_{10}(k_{\text{cat}})| \le 0.10$ (CatPred/CataPro).
