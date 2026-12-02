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

The original prompts, agent reports, assessments, and analysis outputs retain their original bytes. Evaluator comparisons are split at the historical Agent Results heading and their links point to the migrated files or the pinned source. The Mpro evaluator review reconciles the platform failure markers (`Score=100.0`, `Pose=-1`, and `Docking failed`) with the agent-reported coverage and links to its original version. The reconstructed task profiles describe the published input and output contract.

The original workspaces provided six files used by ten receipt-verified D2R jobs and two files used by the Mpro docking job. The run records link those snapshots to the parameters captured at submission and to selected events from the original agent traces. The D2R follow-up calls have narrower provenance. Whole-workflow timestamps, execution code revisions, resolved backend settings, and worker logs remain unavailable. An original Mpro source checksum manifest is unavailable. The source input manifest documents the SHA-256 checksums reconstructed from the pinned Git blobs.

Layout choices follow the root naming table: task directories use the ID-plus-slug form and run records are named `run.json`. No `src/` or `tests/` directory is included because the environment has no reusable package or test suite; `scripts/validate_run_records.py` is its technical check.

## Historical artifact filenames

The seven derived result files match their original workspace files byte for byte. Their normalized names use the content checksum and original path to identify each file, `python` as the producing tool, the UTC time of the successful write recorded in the agent trace, and the run reference from `run.json`.

The Python writes combine or reformat results from earlier scientific jobs. The model field uses `unreported` for the missing standalone model identifier. The `metadata` parameter field points to the recorded transformations in each provenance entry. Review this application of the [repository fallback for historical exports](https://github.com/boltzmannlabs/science-environments/blob/3fdc6433a876be967c79bdd6c34398a0a150dd5b/environments/enzyme-variant-optimization/README.md#explicit-fallback-for-historical-exports).

- [D2R original and stored filenames](results/TASK-001/RUN-RSI/provenance.json) and [Python write events](runs/TASK-001/RUN-RSI/execution-trace.json)
- [Mpro original and stored filenames](results/TASK-002/RUN-20261113-92fadb/provenance.json) and [Python write event](runs/TASK-002/RUN-20261113-92fadb/execution-trace.json)
