# Evaluation Report — `TASK-004` / `run_20261222_122702_5dd5b8`

## Evaluation metadata
- **Environment:** `enzyme-cascade-and-pathways`
- **Task ID:** `TASK-004` ([task.md](../../../tasks/TASK-004-kred-gdh-microreactor-ode/task.md))
- **Run ID:** `run_20261222_122702_5dd5b8`
- **Configuration:** `agent-alone` · model `qwen4-35b` (`boltzmann_models`) · `goal_mode=False`
- **Evaluator:** Automated deterministic Tier-1 verifier (`scripts/enzyme_eval/auto_evaluate_run.py`), reviewed by Rajesh Chowdary (`Rajesh-Nimmalapudi`)
- **Rubric version:** `four-stage-enzyme-auto-v1.0`
- **Evaluation status:** `completed` · **Verifier reward:** `0.6` · **Verifier success:** `False`

## Four-stage scores

| Stage | Classification | Regression (0–10) |
|---|---:|---:|
| `hypothesis_generation` | `0` | `5.0` |
| `workflow_planning` | `0` | `4.0` |
| `workflow_execution` | `1` | `8.0` |
| `outcome` | `0` | `6.0` |
| **Overall mean** | — | **5.8** |

## Verifier notes / reason codes

- `domain_metrics:unobserved_selected_candidate`

## Verifiable evidence & integrity

| Artifact | Role | SHA-256 (prefix) |
|---|---|---|
| [run.json](../../../runs/TASK-004/run_20261222_122702_5dd5b8/run.json) | Execution metadata | `040d5ab588d97176…` |
| [jobs.json](../../../runs/TASK-004/run_20261222_122702_5dd5b8/jobs.json) | Recorded tool/script executions | `e2fac42752fc2271…` |
| [RUN_PLAN.json](../../../runs/TASK-004/run_20261222_122702_5dd5b8/RUN_PLAN.json) | Frozen pre-execution plan | `b81f34811344df69…` |
| [REPORT.md](REPORT.md) | Run scientific report | `92ef25c28d939eb4…` |
| [selection_seal.json](selection_seal.json) | Selection seal | `9dd7620db180837a…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage record | `4887a7f1c951dff4…` |
| [observations.csv](artifacts/sha256-affd07f2a262fbce-3e5f7135_agent-scientist_20261222T122702Z_5dd5b8_qwen4-35b_unreported.csv) | Normalized scientific artifact (`sha256-affd07f2a262fbce-3e5f7135_agent-scientist_20261222T122702Z_5dd5b8_qwen4-35b_unreported.csv`) | `affd07f2a262fbce…` |
| [selection.csv](artifacts/sha256-2f932dc3e0b3e281-bc803f2a_agent-scientist_20261222T122702Z_5dd5b8_qwen4-35b_unreported.csv) | Normalized scientific artifact (`sha256-2f932dc3e0b3e281-bc803f2a_agent-scientist_20261222T122702Z_5dd5b8_qwen4-35b_unreported.csv`) | `2f932dc3e0b3e281…` |
