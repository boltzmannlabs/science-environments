# Reference Data (Evaluator-Only): efr_foldseek_remote_homolog_mining

> **Isolation Notice:** Never expose this file to the tested agent during execution.

- **Source:** van Kempen, M., Kim, S. S., Tumescheit, C., Mirdita, M., Lee, J., Gilchrist, C. L. M., Söding, J., & Steinegger, M. (2024), *"Fast and accurate protein structure search with Foldseek"*, *Nature Biotechnology*, 42(2), 243–246, DOI: [`10.1038/s41587-023-01773-0`](https://doi.org/10.1038/s41587-023-01773-0).
- **Target / Dataset:** See task specification
- **In Silico Metrics & Acceptance Thresholds:** Query-normalized `TM-score >= 0.50` (same-fold gate; `>= 0.40` permissive remote-homolog gate), aligned catalytic-residue conservation `>= 60%`, EC transfer `Hit@1 >= 0.65`, and `AUROC >= 0.85` over BLASTp twilight-zone baseline.
