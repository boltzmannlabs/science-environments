# Reference Data (Evaluator-Only): task_018_seq2topt_sequence_based_metric_shift_predi

> **Isolation Notice:** Never expose this file to the tested agent during execution.

- **Source:** Qiu, S., Hu, B., Zhao, J., Xu, W., & Yang, A. (2025). *Seq2Topt: a sequence-based deep learning predictor of enzyme optimal temperature*. *Briefings in Bioinformatics*, 26(2), bbaf114. DOI: [10.1093/bib/bbaf114](https://doi.org/10.1093/bib/bbaf114)
- **Target / Dataset:** Seq2Topt curated enzyme $T_{\text{opt}}$ test split + mesophilic-to-thermophilic engineering pairs.
- **In Silico Metrics & Acceptance Thresholds:** - Test-set $T_{\text{opt}}$ prediction RMSE $\le 12.5^\circ\text{C}$ and $R^2 \ge 0.55$; for mesophilic parent engineering, top-5 variants achieve predicted $\Delta T_{\text{opt}} \ge +8.0^\circ\text{C}$ with $\le 5$ mutations.
