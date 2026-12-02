# Tasks

Each `tasks/<TASK-ID>-<slug>/task.md` defines its target, inputs, design constraints, metrics and required outputs.

| Task | Scientific assignment | Benchmark |
|---|---|---|
| [TASK-001 · TNF-α × IL-23](TASK-001-tnf-il23-tandem-vhh-design/task.md) | Tandem VHH domain order and linker design | [Reference](../benchmark/definitions/BM-001/reference.md) |
| [TASK-002 · TNF-α × IL-6R](TASK-002-tnf-il6r-tandem-scfv-optimization/task.md) | Tandem scFv architecture optimization | [Reference](../benchmark/definitions/BM-002/reference.md) |
| [TASK-003 · EGFR × MET](TASK-003-egfr-met-arm-optimization/task.md) | EGFR-arm mutation-effect assessment | [Reference](../benchmark/definitions/BM-003/reference.md) |
| [TASK-004 · EGFR × IL-12/IL-23](TASK-004-egfr-il12-il23-chain-pairing/task.md) | CH1–Cκ heavy/light-chain pairing | [Reference](../benchmark/definitions/BM-004/reference.md) |
| [TASK-005 · Fc heterodimer](TASK-005-fc-heterodimer-design/task.md) | Intended versus competing Fc assembly | [Reference](../benchmark/definitions/BM-005/reference.md) |

Use stable IDs `TASK-001`–`TASK-005` in configuration, run, result and benchmark metadata. Benchmark definitions use `BM-001`–`BM-005`. Reference assessment preserves source identities; new designs follow the task's permitted edits and use matched controls.

[Configuration](../config/README.md) · [Runs](../runs/README.md) · [Results](../results/README.md) · [Benchmarks](../benchmark/README.md)

## Task ID migration

The initial PR identifiers map to the stable IDs below. Scientific task scope and reference values are unchanged.

| Previous task ID | Stable task ID | Benchmark ID |
|---|---|---|
| `task_001_tnf_il23_tandem_vhh_design` | `TASK-001` | `BM-001` |
| `task_002_tnf_il6r_tandem_scfv_optimization` | `TASK-002` | `BM-002` |
| `task_003_egfr_met_arm_optimization` | `TASK-003` | `BM-003` |
| `task_004_egfr_il12_il23_chain_pairing` | `TASK-004` | `BM-004` |
| `task_005_fc_heterodimer_design` | `TASK-005` | `BM-005` |
