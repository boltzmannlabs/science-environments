# Evaluation Report — `TASK-013` / `run_20261215_053212_0cf15b`

## Evaluation metadata
- **Environment:** `enzyme-directed-evolution`
- **Task ID:** `TASK-013` ([task.md](../../../tasks/TASK-013-phoq-epistatic-active-learning/task.md))
- **Run ID:** `run_20261215_053212_0cf15b`
- **Configuration:** `agent-alone` · model `inkling` (`boltzmann_models`) · `goal_mode=False`
- **Evaluator:** Automated deterministic Tier-1 verifier (`scripts/enzyme_eval/auto_evaluate_run.py`), reviewed by Rajesh Chowdary (`Rajesh-Nimmalapudi`)
- **Rubric version:** `four-stage-enzyme-auto-v1.0`
- **Evaluation status:** `completed` · **Verifier reward:** `1.0` · **Verifier success:** `True`

## Four-stage scores

| Stage | Classification | Regression (0–10) |
|---|---:|---:|
| `hypothesis_generation` | `0` | `4.0` |
| `workflow_planning` | `1` | `7.0` |
| `workflow_execution` | `1` | `8.0` |
| `outcome` | `1` | `10.0` |
| **Overall mean** | — | **7.2** |

## Verifiable evidence & integrity

| Artifact | Role | SHA-256 (prefix) |
|---|---|---|
| [run.json](../../../runs/TASK-013/run_20261215_053212_0cf15b/run.json) | Execution metadata | `c9acadd9119e6c8a…` |
| [jobs.json](../../../runs/TASK-013/run_20261215_053212_0cf15b/jobs.json) | Recorded tool/script executions | `7a81bfcec1af01bb…` |
| [RUN_PLAN.json](../../../runs/TASK-013/run_20261215_053212_0cf15b/RUN_PLAN.json) | Frozen pre-execution plan | `18a59c258e5a7a67…` |
| [REPORT.md](REPORT.md) | Run scientific report | `9ce36d67b6580af4…` |
| [selection_seal.json](selection_seal.json) | Selection seal | `2da2e1c17641be2e…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage record | `bd70ad2e127f1bf5…` |
| [observations.csv](artifacts/sha256-3952e8150808283a-3e5f7135_agent-scientist_20261215T053212Z_0cf15b_inkling_unreported.csv) | Normalized scientific artifact (`sha256-3952e8150808283a-3e5f7135_agent-scientist_20261215T053212Z_0cf15b_inkling_unreported.csv`) | `3952e8150808283a…` |
| [selection.csv](artifacts/sha256-e3ae3351c8355576-bc803f2a_agent-scientist_20261215T053212Z_0cf15b_inkling_unreported.csv) | Normalized scientific artifact (`sha256-e3ae3351c8355576-bc803f2a_agent-scientist_20261215T053212Z_0cf15b_inkling_unreported.csv`) | `e3ae3351c8355576…` |
