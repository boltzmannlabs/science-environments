# Reference Data (Evaluator-Only): task_021_foldx_5_0_evoef2_thermompnn_consensus_metr

> **Isolation Notice:** Never expose this file to the tested agent during execution.

- **Source:** Delgado, J. et al. (2019). *FoldX 5.0*. *Bioinformatics*. DOI: [10.1093/bioinformatics/btz184](https://doi.org/10.1093/bioinformatics/btz184); Huang, X. et al. (2020). *EvoEF2*. *Bioinformatics*. DOI: [10.1093/bioinformatics/btz740](https://doi.org/10.1093/bioinformatics/btz740); Dieckhaus, H. et al. (2024). *ThermoMPNN*. *PNAS*. DOI: [10.1073/pnas.2314853121](https://doi.org/10.1073/pnas.2314853121)
- **Target / Dataset:** Site-saturation mutagenesis (SSM) library on a benchmark enzyme structure (e.g., `5XJH` or `6QGA`).
- **In Silico Metrics & Acceptance Thresholds:** - Score all single-point variants across non-catalytic residues with FoldX 5.0, EvoEF2, and ThermoMPNN; select consensus top-10 where all three predictors agree $\Delta\Delta G \le -1.0\text{ kcal/mol}$ and inter-predictor Spearman $\rho \ge 0.45$.
