**Task ID:** `TASK-013`

**Task:** [NAC/LEF MD screening](../../tasks/TASK-013-denovo-nac-lef-md-screening/task.md)

## Evaluation Criteria

| Criterion | Specification |
| --- | --- |
| Verifier type | `hybrid_python_plus_judge` (`structural_engineering`) |
| Deterministic checks | `hybrid_python_plus_judge` — Python parses MD geometric time-series CSVs & TUPÃ field logs to recompute NAC %, mean RMSD, and `|E_proj|` consistency against `REPORT.md`; judge verifies setup/hypothesis. |
| Target metrics | `motif_rmsd_A`, `sc_rmsd_A`, `plddt`, `iptm`, `ligand_rmsd_A`, `barrier_kcal_mol` |
| Component weights | artifacts_and_provenance: 0.25, tool_execution_and_anti_cheat: 0.35, domain_metrics: 0.4 |

## Reference and Run Links

- Reference data: [`benchmark/reference_data/TASK-013/reference.md`](../reference_data/TASK-013/reference.md)
- Config: [`config/tasks/TASK-013.json`](../../config/tasks/TASK-013.json)
- Run record: [`runs/TASK-013/run_001_nac_lef_md_20261218T065000Z/run.json`](../../runs/TASK-013/run_001_nac_lef_md_20261218T065000Z/run.json)
- Result report: [`results/TASK-013/run_001_nac_lef_md_20261218T065000Z/REPORT.md`](../../results/TASK-013/run_001_nac_lef_md_20261218T065000Z/REPORT.md)
- Benchmark comparison: [`benchmark/evaluation/TASK-013/comparisons/agent_scientist_vs_reference.md`](../evaluation/TASK-013/comparisons/agent_scientist_vs_reference.md)
