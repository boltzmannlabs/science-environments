# Reference Data (Evaluator-Only): task_028_bsla_polar_surface_engineering_for_dmso_to

> **Isolation Notice:** Never expose this file to the tested agent during execution.

- **Source:** Cui, H., Zhang, L., Jaeger, K.-E., Schwaneberg, U., & Davari, M. D. (2020/2022). *ACS Catalysis*, 10(24), 14847–14856. DOI: [10.1021/acscatal.0c03233](https://doi.org/10.1021/acscatal.0c03233); *ChemSusChem*, 15, e202102551. DOI: [10.1002/cssc.202102551](https://doi.org/10.1002/cssc.202102551)
- **Target / Dataset:** *Bacillus subtilis* Lipase A (`BsLA`, PDB: `1ISP` / `1R50`), catalytic triad Ser77–Asp133–His156.
- **In Silico Metrics & Acceptance Thresholds:** - Design $\ge 5$ surface-polar/charged variants ($\text{SASA} > 25\%$, distance $> 8\text{ \AA}$ from Ser77) that increase predicted surface polarity/hydration score while preserving FoldX $\Delta\Delta G \le 0.0\text{ kcal/mol}$ and active-site triad geometry (C$\alpha$ RMSD $\le 0.5\text{ \AA}$).
