# Benchmark definition — TASK-005 (Antibody–myotoxin II complex pH-dependent hydration and clustering)

- **Task definition:** [TASK-005](../../../tasks/TASK-005-antibody-complex-ph-dependent-hydration-and-clustering/task.md)
- **Target complex:** `A05` / `TPL0552_01_A05` paired variable domains in complex with *Bothrops asper* myotoxin II (`UniProt P24605`, PDB `1Y4L` antigen structure).
- **Primary endpoints:**
  1. Light-chain `His91`–water local interaction energy at `pH 7.5` vs `pH 5.5`.
  2. Conformational cluster counts under matched neutral (`pH 7.5`) and acidic (`pH 5.5` / `pH 5.0` protonation-prep check) conditions (`3×100 ns` CpH titration + `3×1 µs` `ff14SB/TIP3P`, `300 K`, `1 bar`).
- **Required workflow & gates:** Verified starting coordinates (`TPL0552_01_A05` Fab vs public `TPL0552_02_A05` scFv distinction), strict input-freeze gate before production MD.
