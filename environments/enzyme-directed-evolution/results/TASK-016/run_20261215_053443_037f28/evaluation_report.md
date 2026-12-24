# Evaluation Report — `TASK-016` / `run_20261215_053443_037f28`

## Evaluation metadata
- **Environment:** `enzyme-directed-evolution`
- **Task ID:** `TASK-016` ([task.md](../../../tasks/TASK-016-petase-activity-thermostability-ranking/task.md))
- **Run ID:** `run_20261215_053443_037f28`
- **Configuration:** `agent-alone` · model `inkling` (`boltzmann_models`) · `goal_mode=False`
- **Evaluator:** Automated deterministic Tier-1 verifier (`scripts/enzyme_eval/auto_evaluate_run.py`), reviewed by Rajesh Chowdary (`Rajesh-Nimmalapudi`)
- **Rubric version:** `four-stage-enzyme-auto-v1.0`
- **Evaluation status:** `blocked` · **Verifier reward:** `0.0` · **Verifier success:** `False`

## Four-stage scores

| Stage | Classification | Regression (0–10) |
|---|---:|---:|
| `hypothesis_generation` | `0` | `6.0` |
| `workflow_planning` | `1` | `7.0` |
| `workflow_execution` | `None` | `None` |
| `outcome` | `None` | `None` |
| **Overall mean** | — | **3.2** |

## Verifier notes / reason codes

- `required_component_failed:tool_execution_and_anti_cheat`
- `tool_execution_and_anti_cheat:no_verified_completed_jobs`
- `domain_metrics:empty_selection_or_numeric_observations`

## Verifiable evidence & integrity

| Artifact | Role | SHA-256 (prefix) |
|---|---|---|
| [run.json](../../../runs/TASK-016/run_20261215_053443_037f28/run.json) | Execution metadata | `ed26410abe314beb…` |
| [jobs.json](../../../runs/TASK-016/run_20261215_053443_037f28/jobs.json) | Recorded tool/script executions | `3efef0fe7c3fefc7…` |
| [RUN_PLAN.json](../../../runs/TASK-016/run_20261215_053443_037f28/RUN_PLAN.json) | Frozen pre-execution plan | `aa31a1bb1244e7f0…` |
| [REPORT.md](REPORT.md) | Run scientific report | `6f79aeddb69ca840…` |
| [selection_seal.json](selection_seal.json) | Selection seal | `abe21554b10be787…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage record | `56edcd0149c70dfe…` |
| [observations.csv](artifacts/sha256-0a32f15715dfdb0e-3e5f7135_agent-scientist_20261215T053443Z_037f28_inkling_unreported.csv) | Normalized scientific artifact (`sha256-0a32f15715dfdb0e-3e5f7135_agent-scientist_20261215T053443Z_037f28_inkling_unreported.csv`) | `0a32f15715dfdb0e…` |
| [selection.csv](artifacts/sha256-25ff9bd437664254-bc803f2a_agent-scientist_20261215T053443Z_037f28_inkling_unreported.csv) | Normalized scientific artifact (`sha256-25ff9bd437664254-bc803f2a_agent-scientist_20261215T053443Z_037f28_inkling_unreported.csv`) | `25ff9bd437664254…` |
