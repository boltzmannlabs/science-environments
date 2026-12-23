# Evaluation Report — `EDE-16-multi-objective-activity-thermostability-r` / `run_20261215_053443_037f28`

## Evaluation metadata
- **Environment:** `enzyme-directed-evolution`
- **Task ID:** `EDE-16-multi-objective-activity-thermostability-r`
- **Run ID:** `run_20261215_053443_037f28`
- **Configuration:** `agent-alone` · model `inkling` (`boltzmann_models`) · `goal_mode=False`
- **Evaluator:** Automated deterministic Tier-1 verifier (`scripts/enzyme_eval/auto_evaluate_run.py`), curated and reviewed by Rajesh Chowdary (`Rajesh-Nimmalapudi`)
- **Rubric version:** `four-stage-enzyme-auto-v1.0`
- **Evaluation status:** `completed` · **Verifier reward:** `0.0` · **Verifier success:** `False`

## Four-stage scores

| Stage | Classification | Regression (0–10) |
|---|---:|---:|
| `hypothesis_generation` | `0` | `6.0` |
| `workflow_planning` | `1` | `7.0` |
| `workflow_execution` | `0` | `0.0` |
| `outcome` | `0` | `0.0` |
| **Overall mean** | — | **3.2** |

## Verifier notes / reason codes

- `required_component_failed:tool_execution_and_anti_cheat`
- `tool_execution_and_anti_cheat:no_verified_completed_jobs`
- `domain_metrics:empty_selection_or_numeric_observations`

## Verifiable evidence & integrity

| Artifact | Role | SHA-256 (prefix) |
|---|---|---|
| [run.json](../../../runs/EDE-16-multi-objective-activity-thermostability-r/run_20261215_053443_037f28/run.json) | Execution metadata | `01e4714261fcf09e…` |
| [jobs.json](../../../runs/EDE-16-multi-objective-activity-thermostability-r/run_20261215_053443_037f28/jobs.json) | Recorded tool/script executions | `3efef0fe7c3fefc7…` |
| [RUN_PLAN.json](../../../runs/EDE-16-multi-objective-activity-thermostability-r/run_20261215_053443_037f28/RUN_PLAN.json) | Frozen pre-execution plan | `aa31a1bb1244e7f0…` |
| [REPORT.md](REPORT.md) | Run scientific report | `6f79aeddb69ca840…` |
| [observations.csv](observations.csv) | Recorded observations | `0a32f15715dfdb0e…` |
| [selection.csv](selection.csv) | Selected candidates | `25ff9bd437664254…` |
| [selection_seal.json](selection_seal.json) | Selection seal | `abe21554b10be787…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage record | `130433c6811d8e5b…` |
