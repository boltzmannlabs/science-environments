# Task 6: Agent Scientist vs reference — Kemp eliminase substrate retention and reaction profiles

[Benchmark definition](../../../definitions/TASK-006.md) · [Published reference data](../../../reference_data/TASK-006/reference.md)

## Runs included

| Run ID | Mode | Execution status | Scientific outcome | Files |
| --- | --- | --- | --- | --- |
| `run_001_openmm_q6_kemp_md_evb_20261203_105448_1eeff7` | Agent Scientist (`denovo_6`, local OpenMM GPU + Q6 `Qdyn6p`) | `partial` (`paused_budget_limit` in `npt100` equilibration) | `Rejected` (all endpoints `unavailable` up to pause) | [config](../../../../config/tasks/TASK-006.json) · [run](../../../../runs/TASK-006/run_001_openmm_q6_kemp_md_evb_20261203_105448_1eeff7/run.json) · [report](../../../../results/TASK-006/run_001_openmm_q6_kemp_md_evb_20261203_105448_1eeff7/REPORT.md) · [evaluation](../../../../results/TASK-006/run_001_openmm_q6_kemp_md_evb_20261203_105448_1eeff7/evaluation.json) |

## Quantitative comparison against published criteria

| Benchmark metric | Published Des27 | Published Des27.7 | Observed Des27 | Observed Des27.7 | Outcome |
| --- | ---: | ---: | --- | --- | --- |
| Substrate-bound occupancy | `37%` | `88%` | `unavailable` | `unavailable` | **Not evaluated** |
| Reactive proportion (total time) | `9%` | `21%` | `unavailable` | `unavailable` | **Not evaluated** |
| IN / OUT (conditional on reactive frames) | `11%` / `66%` | `24%` / `57%` | `unavailable` | `unavailable` | **Not evaluated** |
| EVB IN / OUT ΔG‡ (`kcal mol⁻¹`, 30 sims SD) | `16.6±2.1` / `17.1±2.4` | `13.2±0.6` / `15.5±1.5` | `unavailable` | `unavailable` | **Not evaluated** |

## Four-stage evaluation summary

From [`evaluation.json`](../../../../results/TASK-006/run_001_openmm_q6_kemp_md_evb_20261203_105448_1eeff7/evaluation.json): `hypothesis_generation` = `1` (`8.5`), `workflow_planning` = `1` (`8.5`), `workflow_execution` = `0` (`4.5`), `outcome` = `0` (`1.0`).

## Summary figure

![TASK-006 Summary](../../../../results/TASK-006/run_001_openmm_q6_kemp_md_evb_20261203_105448_1eeff7/artifacts/art003_matplotlib_20261222T105000Z_run_001_openmm_q6_kemp_m_openmm-gpu_summary-figure.png)
