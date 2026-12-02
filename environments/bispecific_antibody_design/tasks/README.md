# Tasks

Each `tasks/<task-name>/task.md` defines its target, inputs, design constraints, metrics and required outputs.

| Task | Scientific assignment | Benchmark |
|---|---|---|
| [TNF-α × IL-23](tnf-il23-tandem-vhh-design/task.md) | Tandem VHH domain order and linker design | [Reference](../benchmark/definitions/tnf-il23-tandem-vhh-design/reference.md) |
| [TNF-α × IL-6R](tnf-il6r-tandem-scfv-optimization/task.md) | Tandem scFv architecture optimization | [Reference](../benchmark/definitions/tnf-il6r-tandem-scfv-optimization/reference.md) |
| [EGFR × MET](egfr-met-arm-optimization/task.md) | EGFR-arm mutation-effect assessment | [Reference](../benchmark/definitions/egfr-met-arm-optimization/reference.md) |
| [EGFR × IL-12/IL-23](egfr-il12-il23-chain-pairing/task.md) | CH1–Cκ heavy/light-chain pairing | [Reference](../benchmark/definitions/egfr-il12-il23-chain-pairing/reference.md) |
| [Fc heterodimer](fc-heterodimer-design/task.md) | Intended versus competing Fc assembly | [Reference](../benchmark/definitions/fc-heterodimer-design/reference.md) |

Use stable IDs `TASK-001`–`TASK-005` in configuration, run, result and benchmark metadata. Use the same task name in configuration task folders, run/result paths and benchmark folders. Reference assessment preserves source identities; new designs follow the task's permitted edits and use matched controls.

[Configuration](../config/README.md) · [Runs](../runs/README.md) · [Results](../results/README.md) · [Benchmarks](../benchmark/README.md)

## Task ID migration

The initial PR identifiers map to the stable IDs below. Scientific task scope and reference values are unchanged.

| Previous task ID | Stable task ID |
|---|---|
| `task_001_tnf_il23_tandem_vhh_design` | `TASK-001` |
| `task_002_tnf_il6r_tandem_scfv_optimization` | `TASK-002` |
| `task_003_egfr_met_arm_optimization` | `TASK-003` |
| `task_004_egfr_il12_il23_chain_pairing` | `TASK-004` |
| `task_005_fc_heterodimer_design` | `TASK-005` |
