**Task ID:** `TASK-010`

**Task:** [ESM3 PETase scaffolding](../../tasks/TASK-010-denovo-esm3-petase-scaffolding/task.md)

## Evaluation Criteria

| Criterion | Specification |
| --- | --- |
| Verifier type | `deterministic_python` (`structural_engineering`) |
| Deterministic checks | `deterministic_python` — align refolded PDB onto triad template (`cRMSD`), compute global `scRMSD`, extract `pLDDT`/`pTM`, and run sequence identity check against natural PETase reference FASTA. |
| Target metrics | `motif_rmsd_A`, `sc_rmsd_A`, `plddt`, `iptm`, `ligand_rmsd_A`, `barrier_kcal_mol` |
| Component weights | artifacts_and_provenance: 0.25, tool_execution_and_anti_cheat: 0.35, domain_metrics: 0.4 |

## Reference and Run Links

- Reference data: [`benchmark/reference_data/TASK-010/reference.md`](../reference_data/TASK-010/reference.md)
- Config: [`config/tasks/TASK-010.json`](../../config/tasks/TASK-010.json)
- Run record: [`runs/TASK-010/run_20261218T0637Z/run.json`](../../runs/TASK-010/run_20261218T0637Z/run.json)
- Result report: [`results/TASK-010/run_20261218T0637Z/REPORT.md`](../../results/TASK-010/run_20261218T0637Z/REPORT.md)
- Benchmark comparison: [`benchmark/evaluation/TASK-010/comparisons/agent_scientist_vs_reference.md`](../evaluation/TASK-010/comparisons/agent_scientist_vs_reference.md)
