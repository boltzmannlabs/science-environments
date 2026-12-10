# Reference Data (Evaluator-Only): task_012_enzyarena_condition_matched_assay_campaign

> **Isolation Notice:** Never expose this file to the tested agent during execution.

- **Source:** Zeng, Z. et al. (2026). *Benchmarking and Experimental Validation of Machine Learning Strategies for Enzyme Engineering* (EnzyArena). *J. Chem. Inf. Model.* DOI: [10.1021/acs.jcim.6c01200](https://doi.org/10.1021/acs.jcim.6c01200) (preprint: `10.64898/2026.03.29.715152`; repo: [zishuozeng/EnzyArena](https://github.com/zishuozeng/EnzyArena))
- **Target / Dataset:** EnzyArena condition-matched mutagenesis campaigns (grouped by assay pH, temperature, and buffer).
- **In Silico Metrics & Acceptance Thresholds:** - Within-campaign NDCG@10 $\ge 0.65$ and Spearman $\rho \ge 0.40$ across $\ge 3$ independent assay campaigns.
