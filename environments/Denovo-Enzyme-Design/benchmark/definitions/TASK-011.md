**Task ID:** `TASK-011`

**Task:** [PLACER ensemble preorganization](../../tasks/TASK-011-denovo-placer-ensemble-preorganization/task.md)

## Evaluation Criteria

| Criterion | Specification |
| --- | --- |
| Verifier type | `deterministic_python` (`structural_engineering`) |
| Deterministic checks | `deterministic_python` — parse PLACER stochastic ensemble PDBs/metrics CSVs, recompute catalytic H-bond/attack distances and ligand/sidechain RMSDs across all samples, verify selection matches pre-declared quantile. |
| Target metrics | `motif_rmsd_A`, `sc_rmsd_A`, `plddt`, `iptm`, `ligand_rmsd_A`, `barrier_kcal_mol` |
| Component weights | artifacts_and_provenance: 0.25, tool_execution_and_anti_cheat: 0.35, domain_metrics: 0.4 |

## Reference and Run Links

- Reference data: [`benchmark/reference_data/TASK-011/reference.md`](../reference_data/TASK-011/reference.md)
- Config: [`config/tasks/TASK-011.json`](../../config/tasks/TASK-011.json)
- Run record: [`runs/TASK-011/run_001/run.json`](../../runs/TASK-011/run_001/run.json)
- Result report: [`results/TASK-011/run_001/REPORT.md`](../../results/TASK-011/run_001/REPORT.md)
- Benchmark comparison: [`benchmark/evaluation/TASK-011/comparisons/agent_scientist_vs_reference.md`](../evaluation/TASK-011/comparisons/agent_scientist_vs_reference.md)
