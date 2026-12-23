# Reference Data (Evaluator-Only): task_017_mhetase_substrate_bound_stability_variant

> **Isolation Notice:** Never expose this file to the tested agent during execution.

- **Source:** Palm, G. J. et al. (2019). *Nature Communications*, 10, 1717. DOI: [10.1038/s41467-019-09326-3](https://doi.org/10.1038/s41467-019-09326-3); Knott, B. C. et al. (2020). *PNAS*, 117(41). DOI: [10.1073/pnas.2006753117](https://doi.org/10.1073/pnas.2006753117)
- **Target / Dataset:** *Ideonella sakaiensis* MHETase (PDB: `6QGA` bound to MHETA; PDB: `6QZ3`).
- **In Silico Metrics & Acceptance Thresholds:** - Screen single/double point mutants outside a $6.0\text{ \AA}$ shell around bound MHETA in `6QGA`; identify $\ge 5$ stabilizing variants with $\Delta\Delta G \le -1.2\text{ kcal/mol}$ and backbone RMSD $\le 0.8\text{ \AA}$.
