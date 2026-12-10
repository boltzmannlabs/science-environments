# Reference Data (Evaluator-Only): TASK-011

> **Isolation Notice:** Never expose this file to the tested agent during execution.

- **Source:** Anishchenko et al. (2025), *PNAS* (`10.1073/pnas.2427161122`); Lauko et al. (2025), *Science* (`10.1126/science.adu2454`).
- **Target / Dataset:** Pre-generated serine hydrolase / retroaldolase design libraries evaluated in apo & substrate/intermediate states with PLACER.
- **In Silico Metrics & Acceptance Thresholds:** PLACER `pRMSD` ranking, ligand RMSD `< 2.0 Å` (strict `< 1.5 Å`), catalytic sidechain heavy-atom RMSD `< 1.0 Å`, preorganization rate (fraction of models with catalytic H-bond / attack distance `<= 3.2 Å`).
