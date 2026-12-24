# Evaluation Report — `TASK-001` / `run_20261222_122656_d9e201`

## Evaluation metadata
- **Environment:** `enzyme-directed-evolution`
- **Task ID:** `TASK-001` ([task.md](../../../tasks/TASK-001-tem1-zero-shot-fitness-ranking/task.md))
- **Run ID:** `run_20261222_122656_d9e201`
- **Configuration:** `agent-alone` · model `qwen4-35b` (`boltzmann_models`) · `goal_mode=False`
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
| [run.json](../../../runs/TASK-001/run_20261222_122656_d9e201/run.json) | Execution metadata | `af3b982a27ff9b8b…` |
| [jobs.json](../../../runs/TASK-001/run_20261222_122656_d9e201/jobs.json) | Recorded tool/script executions | `ed6e4b81e4ac2890…` |
| [RUN_PLAN.json](../../../runs/TASK-001/run_20261222_122656_d9e201/RUN_PLAN.json) | Frozen pre-execution plan | `628c7793ecd7e33d…` |
| [REPORT.md](REPORT.md) | Run scientific report | `65f5c2de19d14822…` |
| [selection_seal.json](selection_seal.json) | Selection seal | `8d9eb562a2166aa2…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage record | `e5f64ca36d602b40…` |
| [observations.csv](artifacts/sha256-f309342b842c7d4a-3e5f7135_agent-scientist_20261222T122656Z_d9e201_qwen4-35b_unreported.csv) | Normalized scientific artifact (`sha256-f309342b842c7d4a-3e5f7135_agent-scientist_20261222T122656Z_d9e201_qwen4-35b_unreported.csv`) | `f309342b842c7d4a…` |
| [selection.csv](artifacts/sha256-609b2603522d6c20-bc803f2a_agent-scientist_20261222T122656Z_d9e201_qwen4-35b_unreported.csv) | Normalized scientific artifact (`sha256-609b2603522d6c20-bc803f2a_agent-scientist_20261222T122656Z_d9e201_qwen4-35b_unreported.csv`) | `609b2603522d6c20…` |
