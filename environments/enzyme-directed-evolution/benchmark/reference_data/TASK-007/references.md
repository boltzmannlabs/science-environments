# Reference Data (Evaluator-Only): TASK-007

> **Isolation Notice:** Never expose this file to the tested agent during execution.

- **Source:** - Markin et al. (2021), *Revealing enzyme functional architecture via high-throughput microfluidic enzyme kinetics*, *Science* 373(6553):eabf8761. DOI: [`10.1126/science.abf8761`](https://doi.org/10.1126/science.abf8761)
- **Target / Dataset:** *Flavobacterium* PafA alkaline phosphatase microfluidic HT-MEK kinetic DMS dataset (~1,036 single variants with measured $\log_{10}(k_{\text{cat}}/K_m)$), 5-fold cross-validation + low-$N$ ($N=96$) random split.
- **In Silico Metrics & Acceptance Thresholds:** - 5-fold Spearman $\rho \ge 0.68$
