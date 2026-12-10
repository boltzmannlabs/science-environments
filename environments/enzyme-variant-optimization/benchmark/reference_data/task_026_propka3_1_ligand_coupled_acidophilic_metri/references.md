# Reference Data (Evaluator-Only): task_026_propka3_1_ligand_coupled_acidophilic_metri

> **Isolation Notice:** Never expose this file to the tested agent during execution.

- **Source:** Søndergaard, C. R., Olsson, M. H. M., Rostkowski, M., & Jensen, J. H. (2011). *Improved Treatment of Ligands and Coupling Effects in Empirical Calculation and Rationalization of $pK_a$ Values* (PROPKA3.1). *J. Chem. Theory Comput.*, 7(7), 2284–2295. DOI: [10.1021/ct200133y](https://doi.org/10.1021/ct200133y)
- **Target / Dataset:** Ligand-bound hydrolase/esterase complex (e.g., `6QGA` MHETase–MHETA or substrate-bound GH complex).
- **In Silico Metrics & Acceptance Thresholds:** - Compute ligand-coupled $\text{p}K_a$ in both apo and holo states; design $\ge 3$ second-shell variants that shift catalytic acid $\text{p}K_a$ downward by $\Delta\text{p}K_a \le -0.7$ in the holo complex while maintaining $\Delta\Delta G_{\text{bind}} \le +0.5\text{ kcal/mol}$.
