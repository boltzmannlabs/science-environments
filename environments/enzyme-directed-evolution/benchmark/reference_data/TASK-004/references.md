# Reference Data (Evaluator-Only): TASK-004

> **Isolation Notice:** Never expose this file to the tested agent during execution.

- **Source:** - Biswas, Khimulya, Alley, Esvelt & Church (2021), *Low-N protein engineering with data-efficient deep learning*, *Nature Methods* 18:389–396. DOI: [`10.1038/s41592-021-01100-y`](https://doi.org/10.1038/s41592-021-01100-y)
- **Target / Dataset:** TEM-1 $\beta$-lactamase (`BLAT_ECOLX_Stiffler_2015` / Firnberg et al. standardized split) with $N \in \{24, 48, 96\}$ randomly sampled single-mutant training sequences (5 fixed seeds) and held-out evaluation on the remaining variants.
- **In Silico Metrics & Acceptance Thresholds:** - Mean Spearman $\rho$ across 5 seeds ($N=96$) $\ge 0.72$ (and $N=24 \ge 0.55$)
