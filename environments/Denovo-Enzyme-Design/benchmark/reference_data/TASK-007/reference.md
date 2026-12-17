# Benchmark: Kemp elimination reaction-surface assessment — TASK-007

Task ID: `TASK-007`
Benchmark definition: [`benchmark/definitions/TASK-007.md`](../../definitions/TASK-007.md)

## Published Results

Source: [Alexandrova et al., *Catalytic Mechanism and Performance of Computationally Designed Enzymes for Kemp Elimination*, JACS 130, 15907–15915 (2008)](https://doi.org/10.1021/ja804040s), Table 1; [full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC2680199/).

| Modeled system | Calculated activation free energy, ΔG‡ |
| --- | --- |
| KE07 | **8.1 kcal mol⁻¹** |
| KE10(V131N) | **13.5 kcal mol⁻¹** |
| KE15 | **12.3 kcal mol⁻¹** |
| KE16 | **Not determined** |

These barriers use PDDG/PM3 QM/MM with Monte Carlo/FEP sampling. Table 1 gives no individual uncertainty intervals. The KE07 discussion separately estimates uncertainty below ±1 kcal mol⁻¹; do not transfer that estimate to the other systems.

## Current scope (run_20261203T105711Z)

The current run uses the reconstructed PDDG-PM3 QM/MM Hamiltonian (AMBER 24.8, ff14SB, 20A TIP3P cap) — a chemically consistent reconstruction, but NOT a reproduction of the 2008 MCPRO/CM3P/OPLS-AA/TIP4P condition. The comparison is therefore honest-but-not-numerical; the 2008 barriers are references, not pass/fail cutoffs.

## Saved workflow results

- [Agent Scientist vs reference comparison](../../evaluation/TASK-007/comparisons/agent_scientist_vs_reference.md)
- [Result report](../../../results/TASK-007/run_20261203T105711Z/REPORT.md)
- [Four-stage evaluation record](../../../results/TASK-007/run_20261203T105711Z/evaluation.json)
