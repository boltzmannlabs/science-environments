# Reference Data (Evaluator-Only): TASK-013

> **Isolation Notice:** Never expose this file to the tested agent during execution.

- **Source:** - Yang et al. (2025), *Active learning-assisted directed evolution*, *Nature Communications* 16:714. DOI: [`10.1038/s41467-025-55987-8`](https://doi.org/10.1038/s41467-025-55987-8)
- **Target / Dataset:** *E. coli* PhoQ sensor kinase 4-site combinatorial interface landscape ($20^4 = 160{,}000$ variants, 1,659 functional peaks). Active-learning loop with initial $N_0=96$ and 3 rounds of $B=96$ ($N=384$ total).
- **In Silico Metrics & Acceptance Thresholds:** - Max fitness discovered@384 $\ge 0.85$ of global optimum
