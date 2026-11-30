# Historical layout migration

The source is the [published environment at `a3c659e610d9`](https://github.com/boltzmannlabs/science-environments/tree/a3c659e610d9560cb1bddc01f01699d177223e3c/environments/small-molecule-hit-identification).
The environment tree at this revision matches the tree on the migration's base branch.

| Historical records | Current location |
| --- | --- |
| `tasks/task_001_d2r_peripheral_candidate_prioritisation_prompt.md` | [Original execution prompt](tasks/TASK-001-d2r-peripheral-candidate-prioritisation/execution-prompt.md) |
| `benchmark/task_001_d2r_peripheral_candidate_prioritisation.md` | [Published reference and criteria](benchmark/definitions/BM-001/README.md) and [historical evaluator review](results/TASK-001/RUN-RSI/benchmark-review.md) |
| `results/task_001_d2r_peripheral_candidate_prioritisation/` | [Result package](results/TASK-001/RUN-RSI/REPORT.md) and [per-file source paths and checksums](results/TASK-001/RUN-RSI/provenance.json) |
| `tasks/task_002_sars_cov2_mpro_hit_prioritisation_prompt.md` | [Original execution prompt](tasks/TASK-002-sars-cov2-mpro-hit-prioritisation/execution-prompt.md) |
| `benchmark/task_002_sars_cov2_mpro_hit_prioritisation.md` | [Published reference and criteria](benchmark/definitions/BM-002/README.md) and [historical evaluator review](results/TASK-002/RUN-20261113-92fadb/benchmark-review.md) |
| `results/task_002_sars_cov2_mpro_hit_prioritisation/` | [Result package](results/TASK-002/RUN-20261113-92fadb/REPORT.md) and [per-file source paths and checksums](results/TASK-002/RUN-20261113-92fadb/provenance.json) |

## Historical identities

- `task_001` maps to `TASK-001`. The D2R report names the workspace run `run_rsi`, mapped to `RUN-RSI`.
- `task_002` maps to `TASK-002`. The Mpro job name supplies the date and run reference used in `RUN-20261113-92fadb`. The run record preserves the full job ID.

The original prompts, agent reports, assessments, and analysis outputs retain their original bytes. Evaluator comparisons are split at the historical Agent Results heading and their links point to the migrated files or the pinned source. The new task profiles describe published inputs and deliverables.

The original workspaces provided six files used by ten receipt-verified D2R jobs and two files used by the Mpro docking job. The run records link those snapshots to the parameters captured at submission and to selected events from the original agent traces. The D2R follow-up calls have narrower provenance. Backend runtime settings and worker logs remain unverified.

## Legacy artifact filenames

The generated-artifact convention requires verified generation metadata for each file. The selected result packages contain derived analysis files with incomplete artifact-level IDs, generation times, model identities or parameter records. They retain portable legacy names pending maintainer review. The D2R `tierA_strict_audit.csv` filename is lowercased on disk, with the original spelling retained in provenance. The documented Vina job timestamp identifies a component job. The generation metadata for the derived ranking and assessment remains unknown.
