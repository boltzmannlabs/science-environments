# Evaluation Report — `TASK-011` / `run_20261215_053213_efd3bf`

## Evaluation metadata
- **Environment:** `enzyme-function-and-retrosynthesis`
- **Task ID:** `TASK-011` ([task.md](../../../tasks/TASK-011-nonnative-substrate-enzyme-ranking/task.md))
- **Run ID:** `run_20261215_053213_efd3bf`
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
| [run.json](../../../runs/TASK-011/run_20261215_053213_efd3bf/run.json) | Execution metadata | `b5725fd87525eea0…` |
| [jobs.json](../../../runs/TASK-011/run_20261215_053213_efd3bf/jobs.json) | Recorded tool/script executions | `042d675c33b48d42…` |
| [RUN_PLAN.json](../../../runs/TASK-011/run_20261215_053213_efd3bf/RUN_PLAN.json) | Frozen pre-execution plan | `44b009d4079d1b7c…` |
| [REPORT.md](REPORT.md) | Run scientific report | `ab64f698d2573992…` |
| [selection_seal.json](selection_seal.json) | Selection seal | `a4cbdc6e30daec01…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage record | `c2a2c46d1f6f294f…` |
| [observations.csv](artifacts/sha256-6efda15f7882e6fa-3e5f7135_agent-scientist_20261215T053213Z_efd3bf_inkling_unreported.csv) | Normalized scientific artifact (`sha256-6efda15f7882e6fa-3e5f7135_agent-scientist_20261215T053213Z_efd3bf_inkling_unreported.csv`) | `6efda15f7882e6fa…` |
| [selection.csv](artifacts/sha256-d5e6c1a0ac87c70d-bc803f2a_agent-scientist_20261215T053213Z_efd3bf_inkling_unreported.csv) | Normalized scientific artifact (`sha256-d5e6c1a0ac87c70d-bc803f2a_agent-scientist_20261215T053213Z_efd3bf_inkling_unreported.csv`) | `d5e6c1a0ac87c70d…` |
