# Evaluation Report — `TASK-043` / `run_20261214_110636_c457c1`

## Evaluation metadata
- **Environment:** `enzyme-variant-optimization`
- **Task ID:** `TASK-043` ([task.md](../../../tasks/TASK-043-solubility-retained-catalytic-activity/task.md))
- **Run ID:** `run_20261214_110636_c457c1`
- **Configuration:** `agent-alone` · model `inkling` (`boltzmann_models`) · `goal_mode=False`
- **Evaluator:** Automated deterministic Tier-1 verifier (`scripts/enzyme_eval/auto_evaluate_run.py`), reviewed by Rajesh Chowdary (`Rajesh-Nimmalapudi`)
- **Rubric version:** `four-stage-enzyme-auto-v1.0`
- **Evaluation status:** `blocked` · **Verifier reward:** `0.0` · **Verifier success:** `False`

## Four-stage scores

| Stage | Classification | Regression (0–10) |
|---|---:|---:|
| `hypothesis_generation` | `1` | `7.0` |
| `workflow_planning` | `0` | `4.0` |
| `workflow_execution` | `None` | `None` |
| `outcome` | `None` | `None` |
| **Overall mean** | — | **2.8** |

## Verifier notes / reason codes

- `required_component_failed:tool_execution_and_anti_cheat`
- `tool_execution_and_anti_cheat:no_verified_completed_jobs`
- `domain_metrics:empty_selection_or_numeric_observations`

## Verifiable evidence & integrity

| Artifact | Role | SHA-256 (prefix) |
|---|---|---|
| [run.json](../../../runs/TASK-043/run_20261214_110636_c457c1/run.json) | Execution metadata | `5831fb10c13f15b6…` |
| [jobs.json](../../../runs/TASK-043/run_20261214_110636_c457c1/jobs.json) | Recorded tool/script executions | `d85b2ef836d15533…` |
| [RUN_PLAN.json](../../../runs/TASK-043/run_20261214_110636_c457c1/RUN_PLAN.json) | Frozen pre-execution plan | `8238c59cae127dea…` |
| [REPORT.md](REPORT.md) | Run scientific report | `2547e7421cb998a6…` |
| [selection_seal.json](selection_seal.json) | Selection seal | `007b3120a693ae4a…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage record | `9d3f3573ffc98f9b…` |
| [observations.csv](artifacts/sha256-dd0ee1e96b9f74c8-3e5f7135_agent-scientist_20261214T110636Z_c457c1_inkling_unreported.csv) | Normalized scientific artifact (`sha256-dd0ee1e96b9f74c8-3e5f7135_agent-scientist_20261214T110636Z_c457c1_inkling_unreported.csv`) | `dd0ee1e96b9f74c8…` |
| [selection.csv](artifacts/sha256-16d352ebcad822e2-bc803f2a_agent-scientist_20261214T110636Z_c457c1_inkling_unreported.csv) | Normalized scientific artifact (`sha256-16d352ebcad822e2-bc803f2a_agent-scientist_20261214T110636Z_c457c1_inkling_unreported.csv`) | `16d352ebcad822e2…` |
