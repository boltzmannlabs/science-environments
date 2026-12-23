# Reference Data (Evaluator-Only): task_045_nsga_ii_multi_objective_variant_cocktail_s

> **Isolation Notice:** Never expose this file to the tested agent during execution.

- **Source:** *Machine Learning-Driven Multi-Objective Optimization of Enzyme Combinations for Plastic Degradation* (2025). *Int. J. Mol. Sci.*, 26(12), 6045. DOI: [10.3390/ijms26126045](https://doi.org/10.3390/ijms26126045); Romero, P. A. & Arnold, F. H. (2012). *PLOS Comput. Biol.*, 8(10), e1002713. DOI: [10.1371/journal.pcbi.1002713](https://doi.org/10.1371/journal.pcbi.1002713)
- **Target / Dataset:** Multi-property enzyme variant library (balancing 4 objectives: $\Delta\Delta G$ stability, $k_{\text{cat}}/K_m$ activity, NetSolP solubility, and active-site structural RMSD).
- **In Silico Metrics & Acceptance Thresholds:** - Run NSGA-II (population $\ge 64$, generations $\ge 20$) over combinatorial mutation space; final hypervolume indicator improves by $\ge 20\%$ over Generation 0, and top-5 knee-point variants outperform WT on $\ge 3$ of 4 objectives without degrading the 4th below WT baseline tolerance.
