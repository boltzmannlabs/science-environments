# Reference Data (Evaluator-Only): ecgem_gecko3_yeast8_heme_flux

> **Isolation Notice:** Never expose this file to the tested agent during execution.

- **Source:** Chen et al. (2024), *"Reconstruction, simulation and analysis of enzyme-constrained metabolic models using GECKO Toolbox 3.0"*, *Nature Protocols* 19, 629–667, DOI: `10.1038/s41596-023-00931-7`; *PNAS* (2022) `ecYeast8` heme engineering, DOI: `10.1073/pnas.2108245119`.
- **Target / Dataset:** `ecYeast8` (*S. cerevisiae* consensus enzyme-constrained GEM) constrained by total protein pool ($\sigma \cdot f \cdot P_{tot}$) to maximize intracellular heme / heterologous pathway flux under aerobic glucose-limited conditions.
- **In Silico Metrics & Acceptance Thresholds:** Feasible growth rate $\mu$ within `10%` of experimental chemostat/batch reference (`h^-1`); maximized heme production flux (`mmol·gDW^-1·h^-1`, achieving `>= 10x` fold-increase over wild-type baseline under engineered gene-expression/enzyme-capacity targets); total enzyme mass budget $\sum_i (MW_i \cdot e_i) \le P_{tot}$ (`residual <= 1e-6 g/gDW`); top-5 enzyme-usage bottleneck genes identified.
