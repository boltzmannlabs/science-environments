# Reference Data (Evaluator-Only): efr_reactzyme_time_and_enzyme_ood

> **Isolation Notice:** Never expose this file to the tested agent during execution.

- **Source:** Hua, C., et al. (2024), *"ReactZyme: A Benchmark for Enzyme-Reaction Prediction"*, *NeurIPS 2024 Datasets and Benchmarks Track*, `arXiv:2408.13659`.
- **Target / Dataset:** See task specification
- **In Silico Metrics & Acceptance Thresholds:** `Hit@1`, `Hit@5`, `Hit@10`, and `MRR` in both `E→R` and `R→E` directions; enforce monotonic rank-score calibration and non-trivial lift over frequency/random baselines.
