
**Task ID:** `TASK-007`

**Task:** [Kemp elimination reaction-surface assessment](../../tasks/TASK-007-kemp-qmmm/task.md)

## Published Results

**Source:** [Alexandrova et al., *Catalytic Mechanism and Performance of Computationally Designed Enzymes for Kemp Elimination*, JACS 130, 15907–15915 (2008)](https://doi.org/10.1021/ja804040s), Table 1; [full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC2680199/).

| Modeled system | Calculated activation free energy, ΔG‡ |
| --- | --- |
| KE07 | **8.1 kcal mol⁻¹** |
| KE10(V131N) | **13.5 kcal mol⁻¹** |
| KE15 | **12.3 kcal mol⁻¹** |
| KE16 | **Not determined** |

These barriers use PDDG/PM3 QM/MM with Monte Carlo/FEP sampling. Table 1 gives no individual uncertainty intervals. The KE07 discussion separately estimates uncertainty below ±1 kcal mol⁻¹; do not transfer that estimate to the other systems.

## Evaluation Criteria

| Criterion | Comparison requirement | Acceptance boundary |
| --- | --- | --- |
| System identity | Recover each exact designed complex, sequence, mutation list and substrate pose; preserve KE10(V131N). | Neither the parent scaffold nor a crystal structure automatically replaces the original designed enzyme–substrate model. |
| Barrier definition | Measure transition-state free energy relative to the connected reactant basin on the coupled proton-transfer/ring-opening surface. | Static geometry, a single electronic energy or an experimental rate-derived estimate is not the requested activation free energy. |
| Method comparability | Retain QM/MM Hamiltonian, protein/solvent representation, protonation, boundary conditions and sampling. | Direct numerical reproduction requires matching PDDG/PM3 QM/MM with Monte Carlo/FEP assumptions; altered methods are reported separately. |
| Convergence and uncertainty | Report window connectivity/overlap, convergence, independent sampling and uncertainty for each system. | Table 1 provides no per-system intervals. The separate KE07 uncertainty estimate below ±1 kcal mol⁻¹ is not transferred to other systems. |
| Completeness | Report valid profiles and unavailable outcomes with supporting diagnostics. | KE16 has no determined published barrier; retain it as unavailable rather than zero. Published barriers are references, not universal pass/fail cutoffs. |

## Current scope and run record

The current `run_20261203T105711Z` uses the reconstructed PDDG-PM3 QM/MM Hamiltonian (AMBER 24.8, ff14SB, 20A TIP3P cap) — not a reproduction of the 2008 QM/FEP condition. It is a separate user-approved reconstruction, labeled `user_approved_reconstructed_models`; no numerical comparison against the published 2008 barriers is claimed. Sampling status: KE07 and KE10(V131N) complete (169/169 windows x2 replicas); KE15/KE16/aqueous_acetate in flight. Analysis (MBAR + 50-replicate bootstrap + connected path) not yet run. No activation free energy has been computed.

- Config: [`config/tasks/TASK-007.json`](../../config/tasks/TASK-007.json)
- Run record: [`runs/TASK-007/run_20261203T105711Z/run.json`](../../runs/TASK-007/run_20261203T105711Z/run.json)
- Result report: [`results/TASK-007/run_20261203T105711Z/REPORT.md`](../../results/TASK-007/run_20261203T105711Z/REPORT.md)
- Benchmark comparison: [`benchmark/evaluation/TASK-007/comparisons/agent_scientist_vs_reference.md`](../evaluation/TASK-007/comparisons/agent_scientist_vs_reference.md)
