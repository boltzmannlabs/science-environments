# Reference Data (Evaluator-Only): TASK-015

> **Isolation Notice:** Never expose this file to the tested agent during execution.

- **Source:** - Mighell et al. (2018), *A Saturation Mutagenesis Approach to Understanding PTEN Lipid Phosphatase Activity and Genotype-Phenotype Relationships*, *AJHG*. DOI: [`10.1016/j.ajhg.2018.03.018`](https://doi.org/10.1016/j.ajhg.2018.03.018)
- **Target / Dataset:** Joint PTEN DMS dataset intersecting lipid phosphatase activity (`Mighell_2018`) and cellular abundance/stability (`Matreyek_2018`). 5-fold CV or multi-round MOBO budget $N=200$ to recover the 2D Pareto frontier (high activity + high abundance).
- **In Silico Metrics & Acceptance Thresholds:** - Dominated Hypervolume (HV) $\ge 0.78$ of ground-truth Pareto frontier HV
