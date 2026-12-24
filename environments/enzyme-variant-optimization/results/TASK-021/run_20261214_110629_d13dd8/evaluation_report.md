# Evaluation Report — `TASK-021` / `run_20261214_110629_d13dd8`

## Evaluation metadata
- **Environment:** `enzyme-variant-optimization`
- **Task ID:** `TASK-021` ([task.md](../../../tasks/TASK-021-consensus-ddg-thermostability-screening/task.md))
- **Run ID:** `run_20261214_110629_d13dd8`
- **Configuration:** `agent-alone` · model `inkling` (`boltzmann_models`) · `goal_mode=False`
- **Evaluator:** Automated deterministic Tier-1 verifier (`scripts/enzyme_eval/auto_evaluate_run.py`), reviewed by Rajesh Chowdary (`Rajesh-Nimmalapudi`)
- **Rubric version:** `four-stage-enzyme-auto-v1.0`
- **Evaluation status:** `completed` · **Verifier reward:** `1.0` · **Verifier success:** `True`

## Four-stage scores

| Stage | Classification | Regression (0–10) |
|---|---:|---:|
| `hypothesis_generation` | `0` | `5.0` |
| `workflow_planning` | `0` | `4.0` |
| `workflow_execution` | `1` | `8.0` |
| `outcome` | `1` | `10.0` |
| **Overall mean** | — | **6.8** |

## Verifiable evidence & integrity

| Artifact | Role | SHA-256 (prefix) |
|---|---|---|
| [run.json](../../../runs/TASK-021/run_20261214_110629_d13dd8/run.json) | Execution metadata | `99d5b85cbe1936dd…` |
| [jobs.json](../../../runs/TASK-021/run_20261214_110629_d13dd8/jobs.json) | Recorded tool/script executions | `cae75407d0403662…` |
| [RUN_PLAN.json](../../../runs/TASK-021/run_20261214_110629_d13dd8/RUN_PLAN.json) | Frozen pre-execution plan | `52501d8f8c05b45d…` |
| [REPORT.md](REPORT.md) | Run scientific report | `b46b2d5f06c9e797…` |
| [selection_seal.json](selection_seal.json) | Selection seal | `8b808f39f04de741…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage record | `d38fcaf9dfdc5233…` |
| [observations.csv](artifacts/sha256-b22c5a616478b4de-3e5f7135_agent-scientist_20261214T110629Z_d13dd8_inkling_unreported.csv) | Normalized scientific artifact (`sha256-b22c5a616478b4de-3e5f7135_agent-scientist_20261214T110629Z_d13dd8_inkling_unreported.csv`) | `b22c5a616478b4de…` |
| [selection.csv](artifacts/sha256-c23f3e0713d21bdf-bc803f2a_agent-scientist_20261214T110629Z_d13dd8_inkling_unreported.csv) | Normalized scientific artifact (`sha256-c23f3e0713d21bdf-bc803f2a_agent-scientist_20261214T110629Z_d13dd8_inkling_unreported.csv`) | `c23f3e0713d21bdf…` |
