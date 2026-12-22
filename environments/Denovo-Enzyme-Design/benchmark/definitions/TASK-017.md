**Task ID:** `TASK-017`

**Task:** [Cofactor-free luciferase design](../../tasks/TASK-017-denovo-cofactor-free-luciferase-design/task.md)

## Evaluation Criteria

| Criterion | Specification |
| --- | --- |
| Verifier type | `hybrid_python_plus_judge` (`structural_engineering`) |
| Deterministic checks | `hybrid_python_plus_judge` — Python verifies refolded RMSDs, `ipTM`/`iPAE`, ligand pose RMSD, catalytic H-bond distance `<= 3.2 Å`, and Boltz-2 decoy ranking; judge grades hypothesis/planning. |
| Target metrics | `motif_rmsd_A`, `sc_rmsd_A`, `plddt`, `iptm`, `ligand_rmsd_A`, `barrier_kcal_mol` |
| Component weights | artifacts_and_provenance: 0.25, tool_execution_and_anti_cheat: 0.35, domain_metrics: 0.4 |

## Reference and Run Links

- Reference data: [`benchmark/reference_data/TASK-017/reference.md`](../reference_data/TASK-017/reference.md)
- Config: [`config/tasks/TASK-017.json`](../../config/tasks/TASK-017.json)
- Run record: [`runs/TASK-017/run_20261218T071000Z/run.json`](../../runs/TASK-017/run_20261218T071000Z/run.json)
- Result report: [`results/TASK-017/run_20261218T071000Z/REPORT.md`](../../results/TASK-017/run_20261218T071000Z/REPORT.md)
- Benchmark comparison: [`benchmark/evaluation/TASK-017/comparisons/agent_scientist_vs_reference.md`](../evaluation/TASK-017/comparisons/agent_scientist_vs_reference.md)
