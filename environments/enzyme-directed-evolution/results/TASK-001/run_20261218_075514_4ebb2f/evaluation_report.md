# Evaluation Report — `TASK-001` / `run_20261218_075514_4ebb2f`

## Evaluation metadata
- **Environment:** `enzyme-directed-evolution`
- **Task ID:** `TASK-001` ([task.md](../../../tasks/TASK-001-tem1-zero-shot-fitness-ranking/task.md))
- **Run ID:** `run_20261218_075514_4ebb2f`
- **Configuration:** `agent-alone` · model `glm-5.4` (`boltzmann_models`) · `goal_mode=False`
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
| [run.json](../../../runs/TASK-001/run_20261218_075514_4ebb2f/run.json) | Execution metadata | `5dda40935be81d0f…` |
| [jobs.json](../../../runs/TASK-001/run_20261218_075514_4ebb2f/jobs.json) | Recorded tool/script executions | `3afe3c87cc80dbba…` |
| [RUN_PLAN.json](../../../runs/TASK-001/run_20261218_075514_4ebb2f/RUN_PLAN.json) | Frozen pre-execution plan | `65097a7a63d6e21b…` |
| [REPORT.md](REPORT.md) | Run scientific report | `855fa38c2a5cf031…` |
| [selection_seal.json](selection_seal.json) | Selection seal | `5d663057ee7c352e…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage record | `9d7227613b626378…` |
| [observations.csv](artifacts/sha256-f214e2fc0bb8716d-3e5f7135_agent-scientist_20261218T075514Z_4ebb2f_glm-5.4_unreported.csv) | Normalized scientific artifact (`sha256-f214e2fc0bb8716d-3e5f7135_agent-scientist_20261218T075514Z_4ebb2f_glm-5.4_unreported.csv`) | `f214e2fc0bb8716d…` |
| [selection.csv](artifacts/sha256-5b645b9b1cca35c1-bc803f2a_agent-scientist_20261218T075514Z_4ebb2f_glm-5.4_unreported.csv) | Normalized scientific artifact (`sha256-5b645b9b1cca35c1-bc803f2a_agent-scientist_20261218T075514Z_4ebb2f_glm-5.4_unreported.csv`) | `5b645b9b1cca35c1…` |
