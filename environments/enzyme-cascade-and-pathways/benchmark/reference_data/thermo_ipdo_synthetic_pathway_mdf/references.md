# Reference Data (Evaluator-Only): thermo_ipdo_synthetic_pathway_mdf

> **Isolation Notice:** Never expose this file to the tested agent during execution.

- **Source:** Liu, Chen, Liu & Zeng (2023), *"Design, Evaluation, and Implementation of Synthetic Isopentyldiol Pathways in Escherichia coli"*, *ACS Synthetic Biology* (preprint *bioRxiv* `10.1101/2023.02.21.529343`).
- **Target / Dataset:** Four non-natural biosynthetic pathways (Routes A, B, C, and D) converting central carbon precursors to isopentyldiol (IPDO) in *E. coli*, evaluated with `equilibrator-api` / `equilibrator-pathway`.
- **In Silico Metrics & Acceptance Thresholds:** Standard transformed $\Delta_r G'^\circ$ and MDF (`kJ/mol`) computed for all 4 routes under standardized concentration bounds; Route D MDF reproduced within `±0.5 kJ/mol` of the `38.37 kJ/mol` benchmark; exact thermodynamic ranking of Routes A–D and bottleneck reaction identification per route.
