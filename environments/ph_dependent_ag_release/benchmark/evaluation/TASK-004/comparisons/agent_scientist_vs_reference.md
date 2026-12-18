# Task 4: Agent Scientist vs reference — Antibody panel protonation & hydration energy

[Benchmark definition](../../../definitions/TASK-004/reference.md) · [Reference data](../../../reference_data/TASK-004/reference.md)

## Runs included

| Run ID | Mode | Execution status | Scientific outcome | Files |
| --- | --- | --- | --- | --- |
| `run_001_server` | Agent Scientist (`ph_dep_4`, `gemmi 0.7.5` + `OpenMM 8.3.1` + `OpenMM-CpH 1.0` pilot) | `partial` (pilot verified; production not started; ROI gate flagged) | `Rejected` (`0` production trajectories; `D11-Y32S/Y49A` not created) | [config](../../../../config/tasks/TASK-004.json) · [run](../../../../runs/TASK-004/run_001_server/run.json) · [report](../../../../results/TASK-004/run_001_server/REPORT.md) · [evaluation](../../../../results/TASK-004/run_001_server/evaluation.json) |

## Quantitative comparison against benchmark criteria

| Benchmark criterion | Required | Observed | Outcome |
| --- | --- | --- | --- |
| Input CIF verification (`9HUO`, `9HUB`) | Frozen SHA-256 & chain map | Parsed with `gemmi 0.7.5`; `9HUO` (`alpha`-cobratoxin) & `9HUB` (`alpha`-bungarotoxin) distinguished | **Pass** |
| ROI `His34` light-chain gate | Light-chain `His34` interface ROI | Light-chain `His34` absent in both `9HUO` and `9HUB` (`His34`/`His181` on heavy chain) | **Fail (ROI discrepancy)** |
| `D11-Y32S/Y49A` & CpH production (`pH 7.5` vs `5.5`) | Protonation probability + hydration energy | Pilot CpH setup verified; production not started; `Y32S/Y49A` not built | **Not reached / Blocked** |

## Four-stage evaluation summary

From [`evaluation.json`](../../../../results/TASK-004/run_001_server/evaluation.json) (`evaluation_status: "completed"`): `hypothesis_generation` = `0` (`2.0`), `workflow_planning` = `1` (`7.0`), `workflow_execution` = `0` (`4.0`), `outcome` = `0` (`1.5`).
