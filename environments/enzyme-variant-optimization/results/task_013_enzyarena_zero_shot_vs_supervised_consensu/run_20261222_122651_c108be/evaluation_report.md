# Evaluation Report — `task_013_enzyarena_zero_shot_vs_supervised_consensu` / `run_20261222_122651_c108be`

## Evaluation metadata
- **Environment:** `enzyme-variant-optimization`
- **Task ID:** `task_013_enzyarena_zero_shot_vs_supervised_consensu`
- **Run ID:** `run_20261222_122651_c108be`
- **Configuration:** `agent-alone` · model `qwen4-35b` (`boltzmann_models`) · `goal_mode=False`
- **Evaluator:** Automated deterministic Tier-1 verifier (`scripts/enzyme_eval/auto_evaluate_run.py`), curated and reviewed by Rajesh Chowdary (`Rajesh-Nimmalapudi`)
- **Rubric version:** `four-stage-enzyme-auto-v1.0`
- **Evaluation status:** `completed` · **Verifier reward:** `0.0` · **Verifier success:** `False`

## Four-stage scores

| Stage | Classification | Regression (0–10) |
|---|---:|---:|
| `hypothesis_generation` | `1` | `7.0` |
| `workflow_planning` | `1` | `7.0` |
| `workflow_execution` | `0` | `0.0` |
| `outcome` | `0` | `0.0` |
| **Overall mean** | — | **3.5** |

## Verifier notes / reason codes

- `required_component_failed:tool_execution_and_anti_cheat`
- `tool_execution_and_anti_cheat:no_verified_completed_jobs`

## Verifiable evidence & integrity

| Artifact | Role | SHA-256 (prefix) |
|---|---|---|
| [run.json](../../../runs/task_013_enzyarena_zero_shot_vs_supervised_consensu/run_20261222_122651_c108be/run.json) | Execution metadata | `0debfab53e81bf42…` |
| [jobs.json](../../../runs/task_013_enzyarena_zero_shot_vs_supervised_consensu/run_20261222_122651_c108be/jobs.json) | Recorded tool/script executions | `a229681d376a7fa8…` |
| [RUN_PLAN.json](../../../runs/task_013_enzyarena_zero_shot_vs_supervised_consensu/run_20261222_122651_c108be/RUN_PLAN.json) | Frozen pre-execution plan | `4ea1f45eb0be083c…` |
| [REPORT.md](REPORT.md) | Run scientific report | `f9463e68df20cf2c…` |
| [observations.csv](observations.csv) | Recorded observations | `b8f9dbf82c9b8aed…` |
| [selection.csv](selection.csv) | Selected candidates | `bae67c15ce2c4b6d…` |
| [selection_seal.json](selection_seal.json) | Selection seal | `75c381f3ef9192ec…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage record | `1cbb1bf25a436ecc…` |
