# Evaluation Report — `TASK-024` / `run_20261214_110635_2f76ad`

## Evaluation metadata
- **Environment:** `enzyme-variant-optimization`
- **Task ID:** `TASK-024` ([task.md](../../../tasks/TASK-024-acid-resistance-point-mutation-design/task.md))
- **Run ID:** `run_20261214_110635_2f76ad`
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
| [run.json](../../../runs/TASK-024/run_20261214_110635_2f76ad/run.json) | Execution metadata | `b6af484402669d8a…` |
| [jobs.json](../../../runs/TASK-024/run_20261214_110635_2f76ad/jobs.json) | Recorded tool/script executions | `8ac907782c4f948b…` |
| [RUN_PLAN.json](../../../runs/TASK-024/run_20261214_110635_2f76ad/RUN_PLAN.json) | Frozen pre-execution plan | `25dec646099ca3b6…` |
| [REPORT.md](REPORT.md) | Run scientific report | `5066fb0cfdceb51c…` |
| [selection_seal.json](selection_seal.json) | Selection seal | `0578db65cbf540a6…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage record | `33fb0d80ed4e8f05…` |
| [observations.csv](artifacts/sha256-53c809f5bbfc34e5-3e5f7135_agent-scientist_20261214T110635Z_2f76ad_inkling_unreported.csv) | Normalized scientific artifact (`sha256-53c809f5bbfc34e5-3e5f7135_agent-scientist_20261214T110635Z_2f76ad_inkling_unreported.csv`) | `53c809f5bbfc34e5…` |
| [selection.csv](artifacts/sha256-16d352ebcad822e2-bc803f2a_agent-scientist_20261214T110635Z_2f76ad_inkling_unreported.csv) | Normalized scientific artifact (`sha256-16d352ebcad822e2-bc803f2a_agent-scientist_20261214T110635Z_2f76ad_inkling_unreported.csv`) | `16d352ebcad822e2…` |
