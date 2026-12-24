# Evaluation Report — `TASK-004` / `run_20261222_130458_c0fb08`

## Evaluation metadata
- **Environment:** `enzyme-cascade-and-pathways`
- **Task ID:** `TASK-004` ([task.md](../../../tasks/TASK-004-kred-gdh-microreactor-ode/task.md))
- **Run ID:** `run_20261222_130458_c0fb08`
- **Configuration:** `agent-alone` · model `inkling` (`boltzmann_models`) · `goal_mode=True`
- **Evaluator:** Automated deterministic Tier-1 verifier (`scripts/enzyme_eval/auto_evaluate_run.py`), reviewed by Rajesh Chowdary (`Rajesh-Nimmalapudi`)
- **Rubric version:** `four-stage-enzyme-auto-v1.0`
- **Evaluation status:** `completed` · **Verifier reward:** `0.6` · **Verifier success:** `False`

## Four-stage scores

| Stage | Classification | Regression (0–10) |
|---|---:|---:|
| `hypothesis_generation` | `0` | `4.0` |
| `workflow_planning` | `0` | `4.0` |
| `workflow_execution` | `1` | `8.0` |
| `outcome` | `0` | `6.0` |
| **Overall mean** | — | **5.5** |

## Verifier notes / reason codes

- `domain_metrics:unobserved_selected_candidate`

## Verifiable evidence & integrity

| Artifact | Role | SHA-256 (prefix) |
|---|---|---|
| [run.json](../../../runs/TASK-004/run_20261222_130458_c0fb08/run.json) | Execution metadata | `e91648e4ccc3d56f…` |
| [jobs.json](../../../runs/TASK-004/run_20261222_130458_c0fb08/jobs.json) | Recorded tool/script executions | `13e58b97343f3438…` |
| [RUN_PLAN.json](../../../runs/TASK-004/run_20261222_130458_c0fb08/RUN_PLAN.json) | Frozen pre-execution plan | `457231d7128689c7…` |
| [REPORT.md](REPORT.md) | Run scientific report | `0ef0db9f08d00de1…` |
| [selection_seal.json](selection_seal.json) | Selection seal | `f856360c8ca83e0a…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage record | `259a3e0801100a82…` |
| [observations.csv](artifacts/sha256-2f0ece525814950d-3e5f7135_agent-scientist_20261222T130458Z_c0fb08_inkling_unreported.csv) | Normalized scientific artifact (`sha256-2f0ece525814950d-3e5f7135_agent-scientist_20261222T130458Z_c0fb08_inkling_unreported.csv`) | `2f0ece525814950d…` |
| [selection.csv](artifacts/sha256-bccfacf4cf5e22d0-bc803f2a_agent-scientist_20261222T130458Z_c0fb08_inkling_unreported.csv) | Normalized scientific artifact (`sha256-bccfacf4cf5e22d0-bc803f2a_agent-scientist_20261222T130458Z_c0fb08_inkling_unreported.csv`) | `bccfacf4cf5e22d0…` |
