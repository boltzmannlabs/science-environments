# Reference Data (Evaluator-Only): efr_clean_promiscuous_halogenase_oxidoreductase

> **Isolation Notice:** Never expose this file to the tested agent during execution.

- **Source:** Yu et al. (2023), *Science*, DOI: [`10.1126/science.adf2465`](https://doi.org/10.1126/science.adf2465) (promiscuous multi-EC & in-house halogenase validation).
- **Target / Dataset:** See task specification
- **In Silico Metrics & Acceptance Thresholds:** Multi-label F1 `>= 0.50`, Multi-EC Recall@k (recovering `>= 2` true EC numbers on promiscuous sequences `>= 0.45`), and AUROC `>= 0.85` on halogenase vs non-halogenase discrimination.
