# Evaluation Report — `TASK-023` / `run_20261214_103057_b5c180`

## Evaluation metadata
- **Environment:** `enzyme-variant-optimization`
- **Task ID:** `TASK-023` ([task.md](../../../tasks/TASK-023-enzyme-phopt-prediction-shift-ranking/task.md))
- **Run ID:** `run_20261214_103057_b5c180`
- **Configuration:** `agent-alone` · model `inkling` (`boltzmann_models`) · `goal_mode=False`
- **Evaluator:** Automated deterministic Tier-1 verifier (`scripts/enzyme_eval/auto_evaluate_run.py`), reviewed by Rajesh Chowdary (`Rajesh-Nimmalapudi`)
- **Rubric version:** `four-stage-enzyme-auto-v1.0`
- **Evaluation status:** `completed` · **Verifier reward:** `1.0` · **Verifier success:** `True`

## Four-stage scores

| Stage | Classification | Regression (0–10) |
|---|---:|---:|
| `hypothesis_generation` | `1` | `7.0` |
| `workflow_planning` | `1` | `7.0` |
| `workflow_execution` | `1` | `8.0` |
| `outcome` | `1` | `10.0` |
| **Overall mean** | — | **8.0** |

## Verifiable evidence & integrity

| Artifact | Role | SHA-256 (prefix) |
|---|---|---|
| [run.json](../../../runs/TASK-023/run_20261214_103057_b5c180/run.json) | Execution metadata | `029fdfbd83440079…` |
| [jobs.json](../../../runs/TASK-023/run_20261214_103057_b5c180/jobs.json) | Recorded tool/script executions | `98fd19e155b624eb…` |
| [RUN_PLAN.json](../../../runs/TASK-023/run_20261214_103057_b5c180/RUN_PLAN.json) | Frozen pre-execution plan | `b1d7b0f905cbb859…` |
| [REPORT.md](REPORT.md) | Run scientific report | `13694f7b9b30a744…` |
| [selection_seal.json](selection_seal.json) | Selection seal | `3ec88d60443015fb…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage record | `a0c8555c1cec82a7…` |
| [observations.csv](artifacts/sha256-faf845b2d4588ef8-3e5f7135_agent-scientist_20261214T103057Z_b5c180_inkling_unreported.csv) | Normalized scientific artifact (`sha256-faf845b2d4588ef8-3e5f7135_agent-scientist_20261214T103057Z_b5c180_inkling_unreported.csv`) | `faf845b2d4588ef8…` |
| [selection.csv](artifacts/sha256-b22da23c3acdf9bf-bc803f2a_agent-scientist_20261214T103057Z_b5c180_inkling_unreported.csv) | Normalized scientific artifact (`sha256-b22da23c3acdf9bf-bc803f2a_agent-scientist_20261214T103057Z_b5c180_inkling_unreported.csv`) | `b22da23c3acdf9bf…` |
