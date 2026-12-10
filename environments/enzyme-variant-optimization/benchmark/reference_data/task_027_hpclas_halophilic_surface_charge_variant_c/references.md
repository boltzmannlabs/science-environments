# Reference Data (Evaluator-Only): task_027_hpclas_halophilic_surface_charge_variant_c

> **Isolation Notice:** Never expose this file to the tested agent during execution.

- **Source:** Hu, S., Wang, X., Wang, Z. et al. (2024). *HPClas: A data-driven approach for identifying halophilic proteins based on catBoost*. *mLife*. DOI: [10.1002/mlf2.12125](https://doi.org/10.1002/mlf2.12125)
- **Target / Dataset:** HPClas halophilic vs. non-halophilic benchmark + surface-acidification engineering of a mesophilic hydrolase (increasing surface Asp/Glu ratio).
- **In Silico Metrics & Acceptance Thresholds:** - HPClas benchmark test AUROC $\ge 0.85$; engineered surface variants (6–12 surface Lys/Arg/neutral $\to$ Asp/Glu substitutions with $\text{SASA} > 30\%$) shift HPClas halophilic probability from $< 0.30$ (WT) to $\ge 0.75$ while keeping FoldX $\Delta\Delta G \le +1.0\text{ kcal/mol}$.
