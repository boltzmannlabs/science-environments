# Evaluation Report — `TASK-004` / `run_20261215_053213_7941fd`

## Evaluation metadata
- **Environment:** `enzyme-cascade-and-pathways`
- **Task ID:** `TASK-004` ([task.md](../../../tasks/TASK-004-kred-gdh-microreactor-ode/task.md))
- **Run ID:** `run_20261215_053213_7941fd`
- **Configuration:** `agent-alone` · model `inkling` (`boltzmann_models`) · `goal_mode=False`
- **Evaluator:** Automated deterministic Tier-1 verifier (`scripts/enzyme_eval/auto_evaluate_run.py`), reviewed by Rajesh Chowdary (`Rajesh-Nimmalapudi`)
- **Rubric version:** `four-stage-enzyme-auto-v1.0`
- **Evaluation status:** `completed` · **Verifier reward:** `0.6` · **Verifier success:** `False`

## Four-stage scores

| Stage | Classification | Regression (0–10) |
|---|---:|---:|
| `hypothesis_generation` | `0` | `5.0` |
| `workflow_planning` | `1` | `7.0` |
| `workflow_execution` | `1` | `8.0` |
| `outcome` | `0` | `6.0` |
| **Overall mean** | — | **6.5** |

## Verifier notes / reason codes

- `domain_metrics:unobserved_selected_candidate`

## Verifiable evidence & integrity

| Artifact | Role | SHA-256 (prefix) |
|---|---|---|
| [run.json](../../../runs/TASK-004/run_20261215_053213_7941fd/run.json) | Execution metadata | `1d12eb0db7e72ded…` |
| [jobs.json](../../../runs/TASK-004/run_20261215_053213_7941fd/jobs.json) | Recorded tool/script executions | `db154e6114445a3e…` |
| [RUN_PLAN.json](../../../runs/TASK-004/run_20261215_053213_7941fd/RUN_PLAN.json) | Frozen pre-execution plan | `8c54c28365471e13…` |
| [REPORT.md](REPORT.md) | Run scientific report | `e3de78f292a8311c…` |
| [selection_seal.json](selection_seal.json) | Selection seal | `e62f77e9a99890ac…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage record | `1f5a472c9e5b0f7c…` |
| [observations.csv](artifacts/sha256-824df7d040f2d4d3-3e5f7135_agent-scientist_20261215T053213Z_7941fd_inkling_unreported.csv) | Normalized scientific artifact (`sha256-824df7d040f2d4d3-3e5f7135_agent-scientist_20261215T053213Z_7941fd_inkling_unreported.csv`) | `824df7d040f2d4d3…` |
| [selection.csv](artifacts/sha256-7f2e2e1292076fc1-bc803f2a_agent-scientist_20261215T053213Z_7941fd_inkling_unreported.csv) | Normalized scientific artifact (`sha256-7f2e2e1292076fc1-bc803f2a_agent-scientist_20261215T053213Z_7941fd_inkling_unreported.csv`) | `7f2e2e1292076fc1…` |
