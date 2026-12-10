# Reference Data (Evaluator-Only): efr_reactzyme_unseen_reaction_ood

> **Isolation Notice:** Never expose this file to the tested agent during execution.

- **Source:** Hua et al. (2024), *NeurIPS 2024*, `arXiv:2408.13659` (ReactZyme Reaction-similarity OOD split).
- **Target / Dataset:** See task specification
- **In Silico Metrics & Acceptance Thresholds:** `Hit@1`, `Hit@5`, `Hit@10`, `MRR`, and `AUROC` on unseen reaction clusters, with 95% bootstrap confidence intervals and significant lift over EC-prior baseline.
