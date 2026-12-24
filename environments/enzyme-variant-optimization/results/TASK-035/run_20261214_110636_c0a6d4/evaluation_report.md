# Evaluation Report — `TASK-035` / `run_20261214_110636_c0a6d4`

## Evaluation metadata
- **Environment:** `enzyme-variant-optimization`
- **Task ID:** `TASK-035` ([task.md](../../../tasks/TASK-035-structure-guided-block-recombination/task.md))
- **Run ID:** `run_20261214_110636_c0a6d4`
- **Configuration:** `agent-alone` · model `inkling` (`boltzmann_models`) · `goal_mode=False`
- **Evaluator:** Automated deterministic Tier-1 verifier (`scripts/enzyme_eval/auto_evaluate_run.py`), reviewed by Rajesh Chowdary (`Rajesh-Nimmalapudi`)
- **Rubric version:** `four-stage-enzyme-auto-v1.0`
- **Evaluation status:** `completed` · **Verifier reward:** `0.0` · **Verifier success:** `False`

## Four-stage scores

| Stage | Classification | Regression (0–10) |
|---|---:|---:|
| `hypothesis_generation` | `1` | `8.0` |
| `workflow_planning` | `0` | `4.0` |
| `workflow_execution` | `0` | `0.0` |
| `outcome` | `0` | `0.0` |
| **Overall mean** | — | **3.0** |

## Verifier notes / reason codes

- `required_component_failed:tool_execution_and_anti_cheat`
- `tool_execution_and_anti_cheat:no_verified_completed_jobs`

## Verifiable evidence & integrity

| Artifact | Role | SHA-256 (prefix) |
|---|---|---|
| [run.json](../../../runs/TASK-035/run_20261214_110636_c0a6d4/run.json) | Execution metadata | `ccf5ce831655e9a5…` |
| [jobs.json](../../../runs/TASK-035/run_20261214_110636_c0a6d4/jobs.json) | Recorded tool/script executions | `338b8f6d4f6fbf3a…` |
| [RUN_PLAN.json](../../../runs/TASK-035/run_20261214_110636_c0a6d4/RUN_PLAN.json) | Frozen pre-execution plan | `fc40484fad11afa9…` |
| [REPORT.md](REPORT.md) | Run scientific report | `8c6433ea9693683a…` |
| [selection_seal.json](selection_seal.json) | Selection seal | `02971588d0157549…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage record | `ffe05295f7fd3998…` |
| [observations.csv](artifacts/sha256-9c401cc9541fdc53-3e5f7135_agent-scientist_20261214T110636Z_c0a6d4_inkling_unreported.csv) | Normalized scientific artifact (`sha256-9c401cc9541fdc53-3e5f7135_agent-scientist_20261214T110636Z_c0a6d4_inkling_unreported.csv`) | `9c401cc9541fdc53…` |
| [selection.csv](artifacts/sha256-8bd253977f57d74d-bc803f2a_agent-scientist_20261214T110636Z_c0a6d4_inkling_unreported.csv) | Normalized scientific artifact (`sha256-8bd253977f57d74d-bc803f2a_agent-scientist_20261214T110636Z_c0a6d4_inkling_unreported.csv`) | `8bd253977f57d74d…` |
