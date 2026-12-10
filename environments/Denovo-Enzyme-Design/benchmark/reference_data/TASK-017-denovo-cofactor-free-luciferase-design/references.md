# Reference Data (Evaluator-Only): TASK-017

> **Isolation Notice:** Never expose this file to the tested agent during execution.

- **Source:** Yeh et al. (2023), *Nature* 614, 774–780 (`10.1038/s41586-023-05696-3`); Boltz-2 (`10.1101/2025.06.14.659707`) & BoltzGen (`10.1101/2025.11.20.689494`).
- **Target / Dataset:** Cofactor-free diphenylterazine (DTZ) oxidative chemiluminescence in NTF2-like / BoltzGen pockets.
- **In Silico Metrics & Acceptance Thresholds:** `pLDDT > 82` (elite `> 92`), backbone `Cα RMSD < 1.4 Å`, pocket `Cβ RMSD < 1.3 Å`, Boltz-2/Chai-1 `ipTM > 0.80`, `iPAE < 10`, DTZ `ligand RMSD < 2.0 Å`, zero clashes, preserved polar H-bond `<= 3.2 Å` to DTZ N1/carbonyl + Boltz-2 affinity enrichment over decoys.
