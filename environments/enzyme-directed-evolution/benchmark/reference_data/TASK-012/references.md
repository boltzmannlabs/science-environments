# Reference Data (Evaluator-Only): TASK-012

> **Isolation Notice:** Never expose this file to the tested agent during execution.

- **Source:** - Yang, Lal, Bowden, Astudillo, Hameedi, Kaur, Hill, Yue & Arnold (2025), *Active learning-assisted directed evolution*, *Nature Communications* 16:714. DOI: [`10.1038/s41467-025-55987-8`](https://doi.org/10.1038/s41467-025-55987-8)
- **Target / Dataset:** TrpB 4-residue active-site combinatorial landscape ($20^4 = 160{,}000$ variants, ~159k assayed). Multi-round active-learning loop: 1st round = 96 random/diverse seed variants, followed by 3–4 rounds of batch size $B=96$ (total query budget $N=384$).
- **In Silico Metrics & Acceptance Thresholds:** - Max fitness discovered within budget $N=384$ $\ge 0.90$ of global optimum (normalized landscape max $= 1.0$)
