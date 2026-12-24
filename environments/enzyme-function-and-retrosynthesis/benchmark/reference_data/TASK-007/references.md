# Reference Data (Evaluator-Only): efr_deepec_proteinfer_ec_bench

> **Isolation Notice:** Never expose this file to the tested agent during execution.

- **Source:** Kim et al. (2023), *Nature Communications*, DOI: [`10.1038/s41467-023-43216-z`](https://doi.org/10.1038/s41467-023-43216-z) (DeepECtransformer); Sanderson et al. (2023), *eLife*, DOI: [`10.7554/eLife.80942`](https://doi.org/10.7554/eLife.80942) (ProteInfer); *EC-Bench*, DOI: [`10.1093/bioadv/vbag004`](https://doi.org/10.1093/bioadv/vbag004).
- **Target / Dataset:** See task specification
- **In Silico Metrics & Acceptance Thresholds:** Weighted F1, Precision, Recall, and AUPRC; exceed ProteInfer baseline (`F1 ≈ 0.166` on `Price-149`) and match/exceed DeepECtransformer (`F1 ≈ 0.351–0.47` on `Price-149`).
