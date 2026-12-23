# Reference Data (Evaluator-Only): task_022_pro_prime_epistatic_combinatorial_thermost

> **Isolation Notice:** Never expose this file to the tested agent during execution.

- **Source:** Bian, J., Tan, P., Nie, T., Hong, L., Yang, G.-Y. et al. (2024). *Optimizing enzyme thermostability by combining multiple mutations using protein language model* (Pro-PRIME). *mLife*, 3(4), 492–504. DOI: [10.1002/mlf2.12151](https://doi.org/10.1002/mlf2.12151)
- **Target / Dataset:** Creatinase combinatorial multi-round engineering benchmark (up to 13+ combined mutations, e.g., `13M4` benchmark reference).
- **In Silico Metrics & Acceptance Thresholds:** - Two-round combinatorial optimization: Round 1 screens single mutants; Round 2 recombines $\ge 5$ beneficial sites into combinatorial variants achieving predicted $\Delta T_m \ge +8.0^\circ\text{C}$ (Pro-PRIME reference `13M4` achieved $+10.19^\circ\text{C}$), FoldX/ThermoMPNN $\Delta\Delta G \le -3.0\text{ kcal/mol}$, and zero active-site clashes.
