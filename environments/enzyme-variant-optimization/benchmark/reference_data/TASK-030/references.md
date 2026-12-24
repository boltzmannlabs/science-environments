# Reference Data (Evaluator-Only): task_030_netsolp_sequence_based_e_coli_solubility_u

> **Isolation Notice:** Never expose this file to the tested agent during execution.

- **Source:** Thumuluri, V., Martiny, H.-M., Almagro Armenteros, J. J., Salomon, J., Nielsen, H., & Johansen, A. R. (2022). *NetSolP: predicting protein solubility in Escherichia coli using language models*. *Bioinformatics*, 38(4), 941–946. DOI: [10.1093/bioinformatics/btab801](https://doi.org/10.1093/bioinformatics/btab801)
- **Target / Dataset:** NetSolP *E. coli* solubility/usability benchmark + poorly soluble target enzyme variant panel.
- **In Silico Metrics & Acceptance Thresholds:** - Benchmark AUROC $\ge 0.72$ on NetSolP test split; engineered variants (2–5 surface substitutions) increase predicted NetSolP solubility score by $\ge +0.15$ and usability score by $\ge +0.12$ over WT.
