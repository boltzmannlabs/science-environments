# Benchmark: Kemp eliminase substrate retention and reaction profiles

Task ID: `TASK-006`  
Benchmark definition: [`benchmark/definitions/TASK-006.md`](../../definitions/TASK-006.md)

## Published Results

Source: [Listov et al., *Complete computational design of high-efficiency Kemp elimination enzymes*, Nature 643, 1421–1427 (2025)](https://doi.org/10.1038/s41586-025-09136-2), Supplementary Tables 2–3.

| Published metric | Des27 | Des27.7 | Scope |
| --- | ---: | ---: | --- |
| Substrate-bound occupancy | `37%` | `88%` | Fraction of total simulation time |
| Reactive proportion | `9%` | `21%` | Fraction of total simulation time |
| IN orientation occupancy | `11%` | `24%` | Conditional on reactive frames |
| OUT orientation occupancy | `66%` | `57%` | Conditional on reactive frames |
| IN EVB ΔG‡ (30 sims, mean ± SD) | `16.6 ± 2.1 kcal mol⁻¹` | `13.2 ± 0.6 kcal mol⁻¹` | Supplementary Table 3 |
| OUT EVB ΔG‡ (30 sims, mean ± SD) | `17.1 ± 2.4 kcal mol⁻¹` | `15.5 ± 1.5 kcal mol⁻¹` | Supplementary Table 3 |

## Saved workflow results

- [Agent Scientist vs reference comparison](../../evaluation/TASK-006/comparisons/agent_scientist_vs_reference.md)
- [Result report](../../../results/TASK-006/run_001_openmm_q6_kemp_md_evb_20261203_105448_1eeff7/REPORT.md)
- [Four-stage evaluation record](../../../results/TASK-006/run_001_openmm_q6_kemp_md_evb_20261203_105448_1eeff7/evaluation.json)
