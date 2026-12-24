# Reference Data (Evaluator-Only): task_034_proteinmpnn_solublempnn_surface_solubiliza

> **Isolation Notice:** Never expose this file to the tested agent during execution.

- **Source:** Dauparas, J. et al. (2022). *Science*, 378(6615), 49–56. DOI: [10.1126/science.add2187](https://doi.org/10.1126/science.add2187); Goverde, C. A., Pacesa, M., Goldbach, N. et al. (2024). *Computational design of soluble and functional membrane protein analogues* (SolubleMPNN). *Nature*, 631, 449–458. DOI: [10.1038/s41586-024-07601-y](https://doi.org/10.1038/s41586-024-07601-y)
- **Target / Dataset:** Enzyme with hydrophobic surface patches; fix core + $8\text{ \AA}$ active-site shell and redesign only solvent-exposed non-catalytic residues using SolubleMPNN / ProteinMPNN.
- **In Silico Metrics & Acceptance Thresholds:** - Refold top-10 designs with ESMFold/AlphaFold2: backbone C$\alpha$ RMSD $\le 1.5\text{ \AA}$ to parent, $\text{pLDDT} \ge 85$, NetSolP/CamSol solubility gain $\ge +0.20$, and 100% conservation of fixed core + $8\text{ \AA}$ active-site shell.
