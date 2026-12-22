**Task ID:** `TASK-016`

**Task:** [Zn metallohydrolase design](../../tasks/TASK-016-denovo-zn-metallohydrolase-design/task.md)

## Evaluation Criteria

| Criterion | Specification |
| --- | --- |
| Verifier type | `hybrid_python_plus_judge` (`structural_engineering`) |
| Deterministic checks | `hybrid_python_plus_judge` — Python enforces all 3 stage gates (coordinate shell geometry, AF2/Chai-1 scores + metal-competition rejection check, PLACER ensemble attack geometry) + provenance `jobs.json` audit; judge grades hypothesis/planning. |
| Target metrics | `motif_rmsd_A`, `sc_rmsd_A`, `plddt`, `iptm`, `ligand_rmsd_A`, `barrier_kcal_mol` |
| Component weights | artifacts_and_provenance: 0.25, tool_execution_and_anti_cheat: 0.35, domain_metrics: 0.4 |

## Reference and Run Links

- Reference data: [`benchmark/reference_data/TASK-016/reference.md`](../reference_data/TASK-016/reference.md)
- Config: [`config/tasks/TASK-016.json`](../../config/tasks/TASK-016.json)
- Run record: [`runs/TASK-016/run_20261218T000000Z/run.json`](../../runs/TASK-016/run_20261218T000000Z/run.json)
- Result report: [`results/TASK-016/run_20261218T000000Z/REPORT.md`](../../results/TASK-016/run_20261218T000000Z/REPORT.md)
- Benchmark comparison: [`benchmark/evaluation/TASK-016/comparisons/agent_scientist_vs_reference.md`](../evaluation/TASK-016/comparisons/agent_scientist_vs_reference.md)
