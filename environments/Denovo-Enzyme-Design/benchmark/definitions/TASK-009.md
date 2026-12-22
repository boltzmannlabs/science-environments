**Task ID:** `TASK-009`

**Task:** [MotifBench-30 scaffolding](../../tasks/TASK-009-denovo-motifbench-30-scaffolding/task.md)

## Evaluation Criteria

| Criterion | Specification |
| --- | --- |
| Verifier type | `deterministic_python` (`structural_engineering`) |
| Deterministic checks | `deterministic_python` — verify fixed sampling budget per case, recompute `motifRMSD` and `scRMSD` from refolded PDBs, run/verify Foldseek cluster deduplication count and aggregate score calculation. |
| Target metrics | `motif_rmsd_A`, `sc_rmsd_A`, `plddt`, `iptm`, `ligand_rmsd_A`, `barrier_kcal_mol` |
| Component weights | artifacts_and_provenance: 0.25, tool_execution_and_anti_cheat: 0.35, domain_metrics: 0.4 |

## Reference and Run Links

- Reference data: [`benchmark/reference_data/TASK-009/reference.md`](../reference_data/TASK-009/reference.md)
- Config: [`config/tasks/TASK-009.json`](../../config/tasks/TASK-009.json)
- Run record: [`runs/TASK-009/run_20261221T120608Z/run.json`](../../runs/TASK-009/run_20261221T120608Z/run.json)
- Result report: [`results/TASK-009/run_20261221T120608Z/REPORT.md`](../../results/TASK-009/run_20261221T120608Z/REPORT.md)
- Benchmark comparison: [`benchmark/evaluation/TASK-009/comparisons/agent_scientist_vs_reference.md`](../evaluation/TASK-009/comparisons/agent_scientist_vs_reference.md)
