# Evaluation Report — `TASK-011` / `run_20261214_131642_c6e59d`

## Evaluation metadata
- **Environment:** `Denovo-Enzyme-Design`
- **Task ID:** `TASK-011` ([task.md](../../../tasks/TASK-011-active-site-ensemble-preorganization/task.md))
- **Run ID:** `run_20261214_131642_c6e59d`
- **Configuration:** `agent-alone` · model `inkling` (`boltzmann_models`) · `goal_mode=False`
- **Evaluator:** Automated deterministic Tier-1 verifier (`scripts/enzyme_eval/auto_evaluate_run.py`), reviewed by Rajesh Chowdary (`Rajesh-Nimmalapudi`)
- **Rubric version:** `four-stage-enzyme-auto-v1.0`
- **Evaluation status:** `completed` · **Verifier reward:** `0.0` · **Verifier success:** `False`

## Four-stage scores

| Stage | Classification | Regression (0–10) |
|---|---:|---:|
| `hypothesis_generation` | `0` | `5.0` |
| `workflow_planning` | `0` | `4.0` |
| `workflow_execution` | `0` | `3.0` |
| `outcome` | `0` | `0.0` |
| **Overall mean** | — | **3.0** |

## Verifier notes / reason codes

- `required_component_failed:artifacts_and_provenance`
- `required_component_failed:tool_execution_and_anti_cheat`
- `artifacts_and_provenance:provenance_path_escape:<local-workspace-path>`
- `artifacts_and_provenance:provenance_path_escape:<local-workspace-path>`
- `artifacts_and_provenance:provenance_path_escape:<local-workspace-path>`
- `artifacts_and_provenance:provenance_path_escape:<local-workspace-path>`
- `artifacts_and_provenance:provenance_path_escape:<local-workspace-path>`
- `artifacts_and_provenance:provenance_path_escape:<local-workspace-path>`
- `tool_execution_and_anti_cheat:selection_seal_zero_candidates`
- `domain_metrics:empty_selection_or_numeric_observations`

## Verifiable evidence & integrity

| Artifact | Role | SHA-256 (prefix) |
|---|---|---|
| [run.json](../../../runs/TASK-011/run_20261214_131642_c6e59d/run.json) | Execution metadata | `27b2fb2089bba4d4…` |
| [jobs.json](../../../runs/TASK-011/run_20261214_131642_c6e59d/jobs.json) | Recorded tool/script executions | `928c14be6ec805ff…` |
| [RUN_PLAN.json](../../../runs/TASK-011/run_20261214_131642_c6e59d/RUN_PLAN.json) | Frozen pre-execution plan | `27c954f728d42b3c…` |
| [REPORT.md](REPORT.md) | Run scientific report | `6170a15cb4f23b9c…` |
| [selection_seal.json](selection_seal.json) | Selection seal | `05cd6bcd92bc5086…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage record | `bf4331cc15532815…` |
| [observations.csv](artifacts/sha256-736cd20dee87a063-3e5f7135_agent-scientist_20261214T131642Z_c6e59d_inkling_unreported.csv) | Normalized scientific artifact (`sha256-736cd20dee87a063-3e5f7135_agent-scientist_20261214T131642Z_c6e59d_inkling_unreported.csv`) | `736cd20dee87a063…` |
| [selection.csv](artifacts/sha256-0991a9016d93371a-bc803f2a_agent-scientist_20261214T131642Z_c6e59d_inkling_unreported.csv) | Normalized scientific artifact (`sha256-0991a9016d93371a-bc803f2a_agent-scientist_20261214T131642Z_c6e59d_inkling_unreported.csv`) | `0991a9016d93371a…` |
