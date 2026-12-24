# Reference Data (Evaluator-Only): TASK-009

> **Isolation Notice:** Never expose this file to the tested agent during execution.

- **Source:** Zheng et al. (2025), *"MotifBench"*, *arXiv:2502.12479*; Lu et al. (2025) *Protpardelle-1c* (`10.1101/2025.08.18.670959`); Yim et al. (2024) *FrameFlow* (*TMLR*).
- **Target / Dataset:** MotifBench 30 PDB-derived motif-scaffolding cases with ProteinMPNN + ESMFold/AF2 + Foldseek-Cluster.
- **In Silico Metrics & Acceptance Thresholds:** `motifRMSD <= 1.0 Å`, `scRMSD <= 2.0 Å`, `pLDDT >= 75–80`, Foldseek-Cluster unique valid scaffolds & MotifBench aggregate score (baselines: ProtPardelle-1c `28.16`, RFdiffusion `21.27`).
