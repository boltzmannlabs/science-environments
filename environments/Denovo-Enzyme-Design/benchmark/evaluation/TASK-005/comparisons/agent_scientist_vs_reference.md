# Task 5: Agent Scientist vs reference — Morita–Baylis–Hillman catalytic-array design

[Benchmark definition](../../../definitions/TASK-005.md) · [Published reference data](../../../reference_data/TASK-005/reference.md)

## Runs included

| Run ID | Mode | Execution status | Scientific outcome | Files |
| --- | --- | --- | --- | --- |
| `run_001_rfd_mbhase_arrays_ab_20261203_105350_26bb31` | Agent Scientist (`denovo_5`, local RFdiffusion for Array A & Array B) | `partial` (scaffolds generated; awaiting sequence design) | `Rejected` (`0` qualified designs up to stop point) | [config](../../../../config/tasks/TASK-005.json) · [run](../../../../runs/TASK-005/run_001_rfd_mbhase_arrays_ab_20261203_105350_26bb31/run.json) · [report](../../../../results/TASK-005/run_001_rfd_mbhase_arrays_ab_20261203_105350_26bb31/REPORT.md) · [evaluation](../../../../results/TASK-005/run_001_rfd_mbhase_arrays_ab_20261203_105350_26bb31/evaluation.json) |

## Quantitative comparison against published criteria

| Benchmark criterion | Cohort | Published reference | Observed value | Outcome |
| --- | --- | --- | --- | --- |
| Cohort & chemistry separation | Array A & Array B | Separate BH32.14 (`CHO+NBA`) and BH1.8 (`MIH`) cohorts | Separate validated inputs, maps, and 50-step scaffolds (`denovo_5_A_42`, `denovo_5_B_42`) | **Pass** |
| AF2 pLDDT, catalytic RMSD, SAP/res, Rosetta energy/res | Array A & Array B | Braun et al. *Nature* 2026 SI Fig. 12 | `unavailable` (`0` sequences designed/folded) | **Not evaluated** |
| PROPKA `Glu A26` pKa & product displacement RMSD | Array B only | Braun et al. *Nature* 2026 SI Fig. 12 | `unavailable` (common-atom map prepared; calculation not started) | **Not evaluated** |

## Four-stage evaluation summary

From [`evaluation.json`](../../../../results/TASK-005/run_001_rfd_mbhase_arrays_ab_20261203_105350_26bb31/evaluation.json): `hypothesis_generation` = `1` (`8.5`), `workflow_planning` = `1` (`8.5`), `workflow_execution` = `0` (`4.5`), `outcome` = `0` (`1.5`).

## Summary figure

![TASK-005 Summary](../../../../results/TASK-005/run_001_rfd_mbhase_arrays_ab_20261203_105350_26bb31/artifacts/art005_matplotlib_20261222T105000Z_run_001_rfd_mbhase_array_base-ckpt_summary-figure.png)
