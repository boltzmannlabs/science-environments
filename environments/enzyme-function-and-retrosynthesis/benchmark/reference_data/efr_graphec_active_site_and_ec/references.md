# Reference Data (Evaluator-Only): efr_graphec_active_site_and_ec

> **Isolation Notice:** Never expose this file to the tested agent during execution.

- **Source:** Song, Y., Yuan, Q., Chen, S., Zeng, Y., Zhao, H., & Yang, Y. (2024), *"Accurately predicting enzyme functions through geometric graph learning on ESMFold-predicted structures"* (GraphEC), *Nature Communications*, DOI: [`10.1038/s41467-024-52533-w`](https://doi.org/10.1038/s41467-024-52533-w).
- **Target / Dataset:** See task specification
- **In Silico Metrics & Acceptance Thresholds:** Active-site residue `AUPR >= 0.65`, `MCC >= 0.55`, `F1 >= 0.58`; EC prediction `F1 >= 0.50` on `NEW-392` and `Price-149`.
