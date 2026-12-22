**Task ID:** `TASK-008`

**Task:** [AME motif scaffolding](../../tasks/TASK-008-denovo-ame-motif-scaffolding/task.md)

## Evaluation Criteria

| Criterion | Specification |
| --- | --- |
| Verifier type | `deterministic_python` (`structural_engineering`) |
| Deterministic checks | `deterministic_python` — parse Chai-1 PDB/CIF outputs + JSON confidence files, recompute heavy-atom motif RMSD & `scRMSD` via Kabsch alignment, check pairwise protein–ligand distances `>= 1.5 Å`, verify `jobs.json` provenance for LigandMPNN & Chai-1. |
| Target metrics | `motif_rmsd_A`, `sc_rmsd_A`, `plddt`, `iptm`, `ligand_rmsd_A`, `barrier_kcal_mol` |
| Component weights | artifacts_and_provenance: 0.25, tool_execution_and_anti_cheat: 0.35, domain_metrics: 0.4 |

## Reference and Run Links

- Reference data: [`benchmark/reference_data/TASK-008/reference.md`](../reference_data/TASK-008/reference.md)
- Config: [`config/tasks/TASK-008.json`](../../config/tasks/TASK-008.json)
- Run record: [`runs/TASK-008/run_001_ame_motif_scaffold/run.json`](../../runs/TASK-008/run_001_ame_motif_scaffold/run.json)
- Result report: [`results/TASK-008/run_001_ame_motif_scaffold/REPORT.md`](../../results/TASK-008/run_001_ame_motif_scaffold/REPORT.md)
- Benchmark comparison: [`benchmark/evaluation/TASK-008/comparisons/agent_scientist_vs_reference.md`](../evaluation/TASK-008/comparisons/agent_scientist_vs_reference.md)
