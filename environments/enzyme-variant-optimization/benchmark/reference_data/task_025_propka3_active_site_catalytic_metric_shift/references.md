# Reference Data (Evaluator-Only): task_025_propka3_active_site_catalytic_metric_shift

> **Isolation Notice:** Never expose this file to the tested agent during execution.

- **Source:** Olsson, M. H. M., Søndergaard, C. R., Rostkowski, M., & Jensen, J. H. (2011). *PROPKA3: Consistent Treatment of Internal and Surface Residues in Empirical $pK_a$ Predictions*. *J. Chem. Theory Comput.*, 7(2), 525–537. DOI: [10.1021/ct100578z](https://doi.org/10.1021/ct100578z)
- **Target / Dataset:** GH11 xylanase / glycoside hydrolase structure with conserved catalytic acid/base Glu and nucleophile Glu.
- **In Silico Metrics & Acceptance Thresholds:** - Raise predicted $\text{p}K_a$ of the catalytic acid/base residue by $\Delta\text{p}K_a \ge +0.8$ units (via second-shell charge/H-bond substitutions $> 4.5\text{ \AA}$ from catalytic atoms) while keeping nucleophile $\text{p}K_a$ below target working pH ($\le 5.5$).
