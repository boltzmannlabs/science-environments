**Task ID:** `TASK-012`

**Task:** [EnzyControl substrate backbone](../../tasks/TASK-012-denovo-enzycontrol-substrate-backbone/task.md)

## Evaluation Criteria

| Criterion | Specification |
| --- | --- |
| Verifier type | `hybrid_python_plus_judge` (`structural_engineering`) |
| Deterministic checks | `hybrid_python_plus_judge` — Python verifies `scRMSD`, `pLDDT`, clash distances, EC classifier output CSV, and affinity/`k_cat` proxy delta; judge grades hypothesis/planning stages. |
| Target metrics | `motif_rmsd_A`, `sc_rmsd_A`, `plddt`, `iptm`, `ligand_rmsd_A`, `barrier_kcal_mol` |
| Component weights | artifacts_and_provenance: 0.25, tool_execution_and_anti_cheat: 0.35, domain_metrics: 0.4 |

## Reference and Run Links

- Reference data: [`benchmark/reference_data/TASK-012/reference.md`](../reference_data/TASK-012/reference.md)
- Config: [`config/tasks/TASK-012.json`](../../config/tasks/TASK-012.json)
- Run record: [`runs/TASK-012/run_20261218_enzycontrol/run.json`](../../runs/TASK-012/run_20261218_enzycontrol/run.json)
- Result report: [`results/TASK-012/run_20261218_enzycontrol/REPORT.md`](../../results/TASK-012/run_20261218_enzycontrol/REPORT.md)
- Benchmark comparison: [`benchmark/evaluation/TASK-012/comparisons/agent_scientist_vs_reference.md`](../evaluation/TASK-012/comparisons/agent_scientist_vs_reference.md)
