# Reference Data (Evaluator-Only): TASK-012

> **Isolation Notice:** Never expose this file to the tested agent during execution.

- **Source:** Song et al. (2025), *"EnzyControl"*, *arXiv:2510.25132*.
- **Target / Dataset:** EnzyBind (11,100 PDBbind enzyme–substrate pairs) & EnzyBench (3,157 enzyme families).
- **In Silico Metrics & Acceptance Thresholds:** Designability (`scRMSD < 2.0 Å`) fraction `>= 0.716`, `pLDDT > 80`, EC match rate `>= 0.504`, zero ligand clashes (`>= 1.5 Å`), binding affinity & `k_cat` proxy gains over baseline.
