# Evaluation Report — `TASK-037` / `run_20261214_110636_34e3c8`

## Evaluation metadata
- **Environment:** `enzyme-variant-optimization`
- **Task ID:** `TASK-037` ([task.md](../../../tasks/TASK-037-multimodal-enzyme-substrate-interaction/task.md))
- **Run ID:** `run_20261214_110636_34e3c8`
- **Configuration:** `agent-alone` · model `inkling` (`boltzmann_models`) · `goal_mode=False`
- **Evaluator:** Automated deterministic Tier-1 verifier (`scripts/enzyme_eval/auto_evaluate_run.py`), reviewed by Rajesh Chowdary (`Rajesh-Nimmalapudi`)
- **Rubric version:** `four-stage-enzyme-auto-v1.0`
- **Evaluation status:** `blocked` · **Verifier reward:** `0.0` · **Verifier success:** `False`

## Four-stage scores

| Stage | Classification | Regression (0–10) |
|---|---:|---:|
| `hypothesis_generation` | `0` | `4.0` |
| `workflow_planning` | `0` | `4.0` |
| `workflow_execution` | `None` | `None` |
| `outcome` | `None` | `None` |
| **Overall mean** | — | **2.0** |

## Verifier notes / reason codes

- `required_component_failed:tool_execution_and_anti_cheat`
- `tool_execution_and_anti_cheat:no_verified_completed_jobs`
- `domain_metrics:empty_selection_or_numeric_observations`

## Verifiable evidence & integrity

| Artifact | Role | SHA-256 (prefix) |
|---|---|---|
| [run.json](../../../runs/TASK-037/run_20261214_110636_34e3c8/run.json) | Execution metadata | `697601ff08d759a4…` |
| [jobs.json](../../../runs/TASK-037/run_20261214_110636_34e3c8/jobs.json) | Recorded tool/script executions | `3e45ef209eab1c12…` |
| [RUN_PLAN.json](../../../runs/TASK-037/run_20261214_110636_34e3c8/RUN_PLAN.json) | Frozen pre-execution plan | `7b2f00f9cf6f8344…` |
| [REPORT.md](REPORT.md) | Run scientific report | `bad71d45d22e0f33…` |
| [selection_seal.json](selection_seal.json) | Selection seal | `e54593b90ebd1dae…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage record | `b029aedf30af0319…` |
| [observations.csv](artifacts/sha256-6efda15f7882e6fa-3e5f7135_agent-scientist_20261214T110636Z_34e3c8_inkling_unreported.csv) | Normalized scientific artifact (`sha256-6efda15f7882e6fa-3e5f7135_agent-scientist_20261214T110636Z_34e3c8_inkling_unreported.csv`) | `6efda15f7882e6fa…` |
| [selection.csv](artifacts/sha256-16d352ebcad822e2-bc803f2a_agent-scientist_20261214T110636Z_34e3c8_inkling_unreported.csv) | Normalized scientific artifact (`sha256-16d352ebcad822e2-bc803f2a_agent-scientist_20261214T110636Z_34e3c8_inkling_unreported.csv`) | `16d352ebcad822e2…` |
