# Reference Data (Evaluator-Only): TASK-008

> **Isolation Notice:** Never expose this file to the tested agent during execution.

- **Source:** - Didi et al. (2026), *FLIP2: Expanding Protein Fitness Landscape Benchmarks for Real-World Machine Learning Applications*, bioRxiv / ICML. DOI: [`10.64898/2026.02.23.707496`](https://doi.org/10.64898/2026.02.23.707496)
- **Target / Dataset:** FLIP2 `AMYLASE` (*Bacillus subtilis* $\alpha$-amylase stain-removal activity variants) evaluated across all three FLIP2 generalization splits: `number` (mutation count extrapolation), `position` (unseen residue positions), and `mutation` (unseen amino acid substitutions).
- **In Silico Metrics & Acceptance Thresholds:** - Mean Spearman $\rho$ across `number`/`position`/`mutation` splits $\ge 0.58$
