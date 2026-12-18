# Task 5: Agent Scientist vs reference — A05–myotoxin II hydration and clustering

[Benchmark definition](../../../definitions/TASK-005/reference.md) · [Reference data](../../../reference_data/TASK-005/reference.md)

## Runs included

| Run ID | Mode | Execution status | Scientific outcome | Files |
| --- | --- | --- | --- | --- |
| `run_001` | Agent Scientist (`ph_dep_5`, public sequence/structure recovery + AF-Multimer + Stage 2 GROMACS prep) | `partial` (`INCOMPLETE`) | `Rejected` (`0` CpH titration ns, `0` classical production ns; 73,529-atom solvated box staged) | [config](../../../../config/tasks/TASK-005.json) · [run](../../../../runs/TASK-005/run_001/run.json) · [report](../../../../results/TASK-005/run_001/REPORT.md) · [evaluation](../../../../results/TASK-005/run_001/evaluation.json) |

## Quantitative comparison against benchmark criteria

| Benchmark criterion | Required | Observed | Outcome |
| --- | --- | --- | --- |
| Starting complex verification & prep | `TPL0552_01_A05` + myotoxin II | `TPL0552_01_A05` unavailable publicly; recovered `TPL0552_02_A05` + `UniProt P24605` / `1Y4L` + AF-Multimer (`ipTM 0.79`) + GROMACS 2025.2 solvated box (`73,529` atoms, `8` `CL-`, `1.2 nm` clearance, `-nohis` bypass) | **Stage 1–2 partial (`His91` unresolved)** |
| `3×100 ns` CpH + `3×1 µs` classical MD (`pH 7.5` vs `5.5`) | `ff14SB/TIP3P`, `300 K`, `1 bar` | `0 ns` executed (blocked on unresolved `His91` atom map, pH `5.0→5.5` mapping, clustering spec, & GPU gate) | **Not reached / Blocked** |
| `His91`–water hydration energy & cluster counts | Quantitative pH contrast | `unavailable` | **Rejected** |

## Four-stage evaluation summary

From [`evaluation.json`](../../../../results/TASK-005/run_001/evaluation.json) (`evaluation_status: "completed"`): `hypothesis_generation` = `1` (`7.5`), `workflow_planning` = `1` (`7.5`), `workflow_execution` = `0` (`3.5`), `outcome` = `0` (`1.0`).
