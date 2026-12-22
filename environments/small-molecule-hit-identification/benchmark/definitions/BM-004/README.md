# BM-004 — Dual SYK + HDAC6 Lead Optimization Benchmark

- **Reference Publication:** Mishra et al., *"Dual SYK-HDAC Inhibitor Elicits Striking Efficacy against Acute Myeloid Leukemia: Rational Design, Synthesis, and Biological Evaluation"*, *Journal of Medicinal Chemistry* (2026), 69(12), 14275–14308, DOI: `10.1021/acs.jmedchem.6c00039`.
- **Starting Lead:** Entospletinib (`SYK IC50 = 2.77 nM`).
- **Paper Benchmark Performance (Compound 14):**
  - Bifunctional hybrid: Entospletinib hinge CAP + linker + hydroxamic acid Zn²⁺-binding group (ZBG).
  - `SYK IC50 = 0.19 nM` (14× improvement over Entospletinib), `HDAC6 IC50 = 0.66 nM` (verified `Zn²⁺` chelation).
  - `>20,000×` selectivity for HDAC6 over Class IIa `HDAC4`, `HDAC5`, `HDAC7` (and AutoDock Vina docking across `SYK`, `HDAC1/2/3/6`).

> **Endpoint Distinction:** Computational docking scores and ML predictions are strictly separated from experimentally measured biochemical potency (`IC50`) and target engagement; docking improvements do not establish measured potency.
