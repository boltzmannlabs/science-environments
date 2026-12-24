# Reference Data (Evaluator-Only): TASK-017

> **Isolation Notice:** Never expose this file to the tested agent during execution.

- **Source:** - Groth, Kerrn, Olsen, Salomon & Boomsma (2024), *Kermut: Composite kernel regression for protein variant effects*, NeurIPS 2024 (Spotlight). DOI: [`10.52202/079017-0929`](https://doi.org/10.52202/079017-0929)
- **Target / Dataset:** ProteinGym `LGK_LIPST_Klesmith_2015` (*Lipomyces starkeyi* levoglucosan kinase) 5-fold `random` and `modulo` splits, requiring both mean fitness predictions $\hat{\mu}_i$ and predictive standard deviations $\hat{\sigma}_i$.
- **In Silico Metrics & Acceptance Thresholds:** - Confidence-interval Expected Calibration Error ($\text{ECE}$) $\le 0.06$
