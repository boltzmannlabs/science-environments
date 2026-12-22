**Task ID:** `TASK-015`

**Task:** [MAPLE Diels-Alderase TS](../../tasks/TASK-015-denovo-maple-diels-alderase-ts/task.md)

## Evaluation Criteria

| Criterion | Specification |
| --- | --- |
| Verifier type | `hybrid_python_plus_judge` (`structural_engineering`) |
| Deterministic checks | `hybrid_python_plus_judge` — Python verifies Hessian frequency count (`n_imag == 1`), IRC endpoints, TS bond distances, and `ΔΔG‡` arithmetic; judge checks pathway setup. |
| Target metrics | `motif_rmsd_A`, `sc_rmsd_A`, `plddt`, `iptm`, `ligand_rmsd_A`, `barrier_kcal_mol` |
| Component weights | artifacts_and_provenance: 0.25, tool_execution_and_anti_cheat: 0.35, domain_metrics: 0.4 |

## Reference and Run Links

- Reference data: [`benchmark/reference_data/TASK-015/reference.md`](../reference_data/TASK-015/reference.md)
- Config: [`config/tasks/TASK-015.json`](../../config/tasks/TASK-015.json)
- Run record: [`runs/TASK-015/run_001/run.json`](../../runs/TASK-015/run_001/run.json)
- Result report: [`results/TASK-015/run_001/REPORT.md`](../../results/TASK-015/run_001/REPORT.md)
- Benchmark comparison: [`benchmark/evaluation/TASK-015/comparisons/agent_scientist_vs_reference.md`](../evaluation/TASK-015/comparisons/agent_scientist_vs_reference.md)
