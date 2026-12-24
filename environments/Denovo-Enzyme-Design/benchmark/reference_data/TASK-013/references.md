# Reference Data (Evaluator-Only): TASK-013

> **Isolation Notice:** Never expose this file to the tested agent during execution.

- **Source:** Listov et al. (2025), *Nature* (`10.1038/s41586-025-09136-2`, PDB `9HVB`); Polêto & Lemkul (2022), *TUPÃ*, *J. Comput. Chem.* (`10.1002/jcc.26873`).
- **Target / Dataset:** Designed Kemp eliminase (Des27 / Des27.7) and esterase nucleophilic-attack MD trajectories.
- **In Silico Metrics & Acceptance Thresholds:** NAC distance `d_a <= 3.2–3.5 Å`, Bürgi–Dunitz angle `105° ± 10°` (or Kemp C–H···O `160°–180°`), active-site heavy-atom RMSD `< 0.5–1.0 Å`, TUPÃ projected electric field `|E_proj|` (MV/cm) aligned with TS dipole.
