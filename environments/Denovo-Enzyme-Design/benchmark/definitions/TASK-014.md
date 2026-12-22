**Task ID:** `TASK-014`

**Task:** [EnerZyme SAM MTase barrier](../../tasks/TASK-014-denovo-enerzyme-sam-mtase-barrier/task.md)

## Evaluation Criteria

| Criterion | Specification |
| --- | --- |
| Verifier type | `deterministic_python` (`structural_engineering`) |
| Deterministic checks | `deterministic_python` — parse NEB/TS energy profiles, check single-point count `< 1,000`, recompute barrier MAE & bond-length error vs held-out DFT reference TS. |
| Target metrics | `motif_rmsd_A`, `sc_rmsd_A`, `plddt`, `iptm`, `ligand_rmsd_A`, `barrier_kcal_mol` |
| Component weights | artifacts_and_provenance: 0.25, tool_execution_and_anti_cheat: 0.35, domain_metrics: 0.4 |

## Reference and Run Links

- Reference data: [`benchmark/reference_data/TASK-014/reference.md`](../reference_data/TASK-014/reference.md)
- Config: [`config/tasks/TASK-014.json`](../../config/tasks/TASK-014.json)
- Run record: [`runs/TASK-014/run_20261218T090000Z/run.json`](../../runs/TASK-014/run_20261218T090000Z/run.json)
- Result report: [`results/TASK-014/run_20261218T090000Z/REPORT.md`](../../results/TASK-014/run_20261218T090000Z/REPORT.md)
- Benchmark comparison: [`benchmark/evaluation/TASK-014/comparisons/agent_scientist_vs_reference.md`](../evaluation/TASK-014/comparisons/agent_scientist_vs_reference.md)
