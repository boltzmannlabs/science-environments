# Reference Data (Evaluator-Only): task_036_ezspecificity_cross_attention_enzyme_subst

> **Isolation Notice:** Never expose this file to the tested agent during execution.

- **Source:** Cui, H., Su, Y., Dean, T. J., Yu, T., Zhang, Z., Peng, J., Shukla, D., & Zhao, H. (2025). *Enzyme specificity prediction using cross-attention graph neural networks* (EZSpecificity). *Nature*. DOI: [10.1038/s41586-025-09697-2](https://doi.org/10.1038/s41586-025-09697-2)
- **Target / Dataset:** EZSpecificity benchmark splits (halogenase/esterase/acyltransferase enzyme–substrate pairs).
- **In Silico Metrics & Acceptance Thresholds:** - Test-set AUROC $\ge 0.85$ and AUPRC $\ge 0.80$ on unseen-substrate / unseen-enzyme splits; for specificity switching, top-5 pocket variants reverse predicted preference ratio $P(\text{target}) / P(\text{native}) \ge 2.0$.
