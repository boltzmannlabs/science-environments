# Reference Data (Evaluator-Only): TASK-014

> **Isolation Notice:** Never expose this file to the tested agent during execution.

- **Source:** Luo & Kulik (2026), *"Enerzyme"*, *arXiv:2607.01362*.
- **Target / Dataset:** SAM-dependent methyltransferase QM-cluster models (up to 545 atoms) + Enerzymette NEB paths.
- **In Silico Metrics & Acceptance Thresholds:** `< 1,000` DFT single-point training configs, barrier MAE `<= 1.5–2.0 kcal/mol` vs DFT, TS bond-length error `< 0.05 Å`, `ΔE‡_enzyme < ΔE‡_uncatalyzed`.
