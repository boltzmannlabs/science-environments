# Evaluation Report — `TASK-018` / `run_20261218_075356_fcf797`

## Evaluation metadata
- **Environment:** `enzyme-directed-evolution`
- **Task ID:** `TASK-018` ([task.md](../../../tasks/TASK-018-cross-enzyme-uncertainty-calibration/task.md))
- **Run ID:** `run_20261218_075356_fcf797`
- **Configuration:** `agent-alone` · model `inkling` (`boltzmann_models`) · `goal_mode=False`
- **Evaluator:** Automated deterministic Tier-1 verifier (`scripts/enzyme_eval/auto_evaluate_run.py`), reviewed by Rajesh Chowdary (`Rajesh-Nimmalapudi`)
- **Rubric version:** `four-stage-enzyme-auto-v1.0`
- **Evaluation status:** `completed` · **Verifier reward:** `1.0` · **Verifier success:** `True`

## Four-stage scores

| Stage | Classification | Regression (0–10) |
|---|---:|---:|
| `hypothesis_generation` | `0` | `4.0` |
| `workflow_planning` | `0` | `4.0` |
| `workflow_execution` | `1` | `8.0` |
| `outcome` | `1` | `10.0` |
| **Overall mean** | — | **6.5** |

## Verifiable evidence & integrity

| Artifact | Role | SHA-256 (prefix) |
|---|---|---|
| [run.json](../../../runs/TASK-018/run_20261218_075356_fcf797/run.json) | Execution metadata | `22123f899c64d821…` |
| [jobs.json](../../../runs/TASK-018/run_20261218_075356_fcf797/jobs.json) | Recorded tool/script executions | `314ffd8c24308ed8…` |
| [RUN_PLAN.json](../../../runs/TASK-018/run_20261218_075356_fcf797/RUN_PLAN.json) | Frozen pre-execution plan | `c2ba9160e06d1832…` |
| [REPORT.md](REPORT.md) | Run scientific report | `59b963d3323d1068…` |
| [selection_seal.json](selection_seal.json) | Selection seal | `f2f87bb2b5694cf6…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage record | `2818b1c9743fc27a…` |
| [observations.csv](artifacts/sha256-5bde0cc322fe23c3-3e5f7135_agent-scientist_20261218T075356Z_fcf797_inkling_unreported.csv) | Normalized scientific artifact (`sha256-5bde0cc322fe23c3-3e5f7135_agent-scientist_20261218T075356Z_fcf797_inkling_unreported.csv`) | `5bde0cc322fe23c3…` |
| [selection.csv](artifacts/sha256-a623c4997f448f3b-bc803f2a_agent-scientist_20261218T075356Z_fcf797_inkling_unreported.csv) | Normalized scientific artifact (`sha256-a623c4997f448f3b-bc803f2a_agent-scientist_20261218T075356Z_fcf797_inkling_unreported.csv`) | `a623c4997f448f3b…` |
