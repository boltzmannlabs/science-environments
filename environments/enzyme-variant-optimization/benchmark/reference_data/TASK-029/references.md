# Reference Data (Evaluator-Only): task_029_bsla_hydration_shell_md_in_binary_organic

> **Isolation Notice:** Never expose this file to the tested agent during execution.

- **Source:** Cui, H. et al. (2020). *ACS Catalysis*. DOI: [10.1021/acscatal.0c03233](https://doi.org/10.1021/acscatal.0c03233); Ingenbosch, K. N. et al. (2022). *J. Org. Chem.*, 87(3), 1669–1678. DOI: [10.1021/acs.joc.1c01136](https://doi.org/10.1021/acs.joc.1c01136)
- **Target / Dataset:** `BsLA` (`1ISP`) WT vs. top-3 engineered polar surface variants in explicit water–DMSO (or water–ACN) co-solvent MD simulations.
- **In Silico Metrics & Acceptance Thresholds:** - Run explicit-solvent MD ($\ge 10\text{ ns}$ per system) in 30% v/v DMSO; top variant retains $\ge 10\%$ higher first-hydration-shell water count ($r \le 3.5\text{ \AA}$ from protein heavy atoms) and lower backbone RMSD ($\le 1.8\text{ \AA}$) than WT, with active-site triad H-bond occupancy $\ge 70\%$.
