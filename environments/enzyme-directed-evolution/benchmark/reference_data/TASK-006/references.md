# Reference Data (Evaluator-Only): TASK-006

> **Isolation Notice:** Never expose this file to the tested agent during execution.

- **Source:** - Notin, Weitzman, Marks & Gal (2023), *ProteinNPT: Improving Protein Property Prediction and Design with Non-Parametric Transformers*, NeurIPS 2023. DOI: [`10.52202/075280-1458`](https://doi.org/10.52202/075280-1458)
- **Target / Dataset:** ProteinGym `HIS7_YEAST_Pokusaeva_2019` (yeast imidazoleglycerol-phosphate dehydratase / HIS7 combinatorial orthologous variants) using ProteinGym 5-fold supervised random/modulo/contiguous splits (focus on 5-fold `random` and `modulo` splits).
- **In Silico Metrics & Acceptance Thresholds:** - 5-fold mean Spearman $\rho \ge 0.78$
