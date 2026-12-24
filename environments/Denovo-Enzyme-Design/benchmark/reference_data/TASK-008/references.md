# Reference Data (Evaluator-Only): TASK-008

> **Isolation Notice:** Never expose this file to the tested agent during execution.

- **Source:** Ahern et al. (2025), *"Atom-level enzyme active site scaffolding using RFdiffusion2"*, *Nature Methods* 23, 96–105, DOI: `10.1038/s41592-025-02975-x`.
- **Target / Dataset:** Atomic Motif Enzyme (AME) benchmark — 41 M-CSA catalytic sites (EC 1–5) as unindexed atom-level functional groups + ligand/TS coordinates.
- **In Silico Metrics & Acceptance Thresholds:** LigandMPNN (8 seqs/backbone) + Chai-1 refold: catalytic-residue heavy-atom motif RMSD `< 1.5 Å` (aligned on backbone `N, Cα, C`), zero protein–ligand clashes `< 1.5 Å`, `pLDDT > 80`, `scRMSD < 2.0 Å`, per-site pass rate across 41 targets.
