# Reference Data (Evaluator-Only): TASK-016

> **Isolation Notice:** Never expose this file to the tested agent during execution.

- **Source:** Kim et al. (2025/2026), *"Computational design of metallohydrolases"*, *Nature* 649, DOI: `10.1038/s41586-025-09746-w`.
- **Target / Dataset:** Tetrahedral `Zn(II)-(His)_3-OH_2` metalloesterase / metallohydrolase DFT theozyme (4-MU ester/amide hydrolysis).
- **In Silico Metrics & Acceptance Thresholds:** Fixed `His_3` Zn coordination + general base + oxyanion hole, zero clashes `>= 1.5 Å`, AF2/Chai-1 backbone `RMSD < 1.5 Å`, motif `RMSD < 1.0 Å`, `pLDDT > 80–85`, `ipTM > 0.80`, Chai-1 metal-competition gate pass, PLACER `ligand RMSD < 1.5–2.0 Å` & `Zn–OH_2···C=O <= 3.2 Å`.
