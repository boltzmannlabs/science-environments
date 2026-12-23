# Evaluation Report — `task_043_metric_solubility_netsolp_camsol_retained` / `run_20261214_110636_c457c1`

## Evaluation metadata
- **Environment:** `enzyme-variant-optimization`
- **Task ID:** `task_043_metric_solubility_netsolp_camsol_retained`
- **Run ID:** `run_20261214_110636_c457c1`
- **Configuration:** `agent-alone` · model `inkling` (`boltzmann_models`) · `goal_mode=False`
- **Evaluator:** Automated deterministic Tier-1 verifier (`scripts/enzyme_eval/auto_evaluate_run.py`), curated and reviewed by Rajesh Chowdary (`Rajesh-Nimmalapudi`)
- **Rubric version:** `four-stage-enzyme-auto-v1.0`
- **Evaluation status:** `completed` · **Verifier reward:** `0.0` · **Verifier success:** `False`

## Four-stage scores

| Stage | Classification | Regression (0–10) |
|---|---:|---:|
| `hypothesis_generation` | `1` | `7.0` |
| `workflow_planning` | `0` | `4.0` |
| `workflow_execution` | `0` | `0.0` |
| `outcome` | `0` | `0.0` |
| **Overall mean** | — | **2.8** |

## Verifier notes / reason codes

- `required_component_failed:tool_execution_and_anti_cheat`
- `tool_execution_and_anti_cheat:no_verified_completed_jobs`
- `domain_metrics:empty_selection_or_numeric_observations`

## Verifiable evidence & integrity

| Artifact | Role | SHA-256 (prefix) |
|---|---|---|
| [run.json](../../../runs/task_043_metric_solubility_netsolp_camsol_retained/run_20261214_110636_c457c1/run.json) | Execution metadata | `0153a54a7f90551a…` |
| [jobs.json](../../../runs/task_043_metric_solubility_netsolp_camsol_retained/run_20261214_110636_c457c1/jobs.json) | Recorded tool/script executions | `d85b2ef836d15533…` |
| [RUN_PLAN.json](../../../runs/task_043_metric_solubility_netsolp_camsol_retained/run_20261214_110636_c457c1/RUN_PLAN.json) | Frozen pre-execution plan | `8238c59cae127dea…` |
| [REPORT.md](REPORT.md) | Run scientific report | `2547e7421cb998a6…` |
| [observations.csv](observations.csv) | Recorded observations | `dd0ee1e96b9f74c8…` |
| [selection.csv](selection.csv) | Selected candidates | `16d352ebcad822e2…` |
| [selection_seal.json](selection_seal.json) | Selection seal | `007b3120a693ae4a…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage record | `2db62920706d7dfd…` |
