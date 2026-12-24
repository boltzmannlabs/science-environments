# Reference Data (Evaluator-Only): TASK-005

> **Isolation Notice:** Never expose this file to the tested agent during execution.

- **Source:** - Luo, Jiang, Yu, Liu, Vo, Ding, Su, Qian, Zhao & Peng (2021), *ECNet is an evolutionary context-integrated deep learning framework for protein engineering*, *Nature Communications* 12:5743. DOI: [`10.1038/s41467-021-25976-8`](https://doi.org/10.1038/s41467-021-25976-8)
- **Target / Dataset:** TEM-1 $\beta$-lactamase single-to-multi-mutant epistatic split (train on single + low-order mutants; evaluate on held-out higher-order multi-mutants with $\ge 2$ mutations).
- **In Silico Metrics & Acceptance Thresholds:** - Held-out multi-mutant Spearman $\rho \ge 0.70$
