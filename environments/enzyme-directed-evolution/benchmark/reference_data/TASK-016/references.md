# Reference Data (Evaluator-Only): TASK-016

> **Isolation Notice:** Never expose this file to the tested agent during execution.

- **Source:** - Seo & Wei (2025), *Decoding PETase diversity through global landscape profiling: toward superior enzymes for plastic recycling*, *Trends in Biochemical Sciences*. DOI: [`10.1016/j.tibs.2025.03.012`](https://doi.org/10.1016/j.tibs.2025.03.012)
- **Target / Dataset:** Curated benchmark of *Ideonella sakaiensis* PETase (*Is*PETase) & homologous PET-hydrolase engineered variants (e.g., DuraPETase, Fast-PETase, HotPETase, ThermoPETase trajectories) with paired experimental $T_m$ ($^\circ\text{C}$) and relative PET-degrading catalytic activity; leave-one-clade/campaign-out split.
- **In Silico Metrics & Acceptance Thresholds:** - Pareto Hypervolume $\ge 0.72$ of oracle HV
