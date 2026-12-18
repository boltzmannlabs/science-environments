# Benchmark definition — TASK-004 (Antibody panel pH-dependent protonation and hydration energy)

- **Task definition:** [TASK-004](../../../tasks/TASK-004-antibody-ph-dependent-protonation-and-hydration-energy/task.md)
- **Target panel:** `A01` / `2555_01_A01` (`alpha`-cobratoxin, PDB `9HUO`), `D11` / `2554_01_D11` (`alpha`-bungarotoxin, PDB `9HUB`), and fixed `D11` light-chain `Y32S/Y49A` variant.
- **Primary endpoints:**
  1. Interface histidine protonated-state probability (`pH 7.5` vs `pH 5.5`).
  2. Mean local histidine–water nonbonded interaction energy across `A01`, `D11`, and `D11-Y32S/Y49A`.
- **Required workflow & gates:** ROI/chain-identity verification (light-chain `His34` gate vs observed heavy-chain `His34`/`His181`), frozen antigen context (`9HUO` vs `9HUB`), matched constant-pH production trajectories (`0` variant design allowed beyond fixed `D11-Y32S/Y49A`).
