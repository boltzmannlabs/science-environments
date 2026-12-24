# Evaluation Report — `TASK-013` / `run_20261214_103053_4aed15`

## Evaluation metadata
- **Environment:** `enzyme-variant-optimization`
- **Task ID:** `TASK-013` ([task.md](../../../tasks/TASK-013-zero-shot-vs-supervised-kinetics/task.md))
- **Run ID:** `run_20261214_103053_4aed15`
- **Configuration:** `agent-alone` · model `inkling` (`boltzmann_models`) · `goal_mode=False`
- **Evaluator:** Automated deterministic Tier-1 verifier (`scripts/enzyme_eval/auto_evaluate_run.py`), reviewed by Rajesh Chowdary (`Rajesh-Nimmalapudi`)
- **Rubric version:** `four-stage-enzyme-auto-v1.0`
- **Evaluation status:** `completed` · **Verifier reward:** `1.0` · **Verifier success:** `True`

## Four-stage scores

| Stage | Classification | Regression (0–10) |
|---|---:|---:|
| `hypothesis_generation` | `1` | `8.0` |
| `workflow_planning` | `0` | `4.0` |
| `workflow_execution` | `1` | `8.0` |
| `outcome` | `1` | `10.0` |
| **Overall mean** | — | **7.5** |

## Verifiable evidence & integrity

| Artifact | Role | SHA-256 (prefix) |
|---|---|---|
| [run.json](../../../runs/TASK-013/run_20261214_103053_4aed15/run.json) | Execution metadata | `8ed652fc79d46388…` |
| [jobs.json](../../../runs/TASK-013/run_20261214_103053_4aed15/jobs.json) | Recorded tool/script executions | `2542546d4909b21e…` |
| [RUN_PLAN.json](../../../runs/TASK-013/run_20261214_103053_4aed15/RUN_PLAN.json) | Frozen pre-execution plan | `c08245bde55d960d…` |
| [REPORT.md](REPORT.md) | Run scientific report | `6c54256149de2cc8…` |
| [selection_seal.json](selection_seal.json) | Selection seal | `fa6a56b2a7177484…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage record | `597a9c2f91b0c8e5…` |
| [observations.csv](artifacts/sha256-052f3d3a7650d8dd-3e5f7135_agent-scientist_20261214T103053Z_4aed15_inkling_unreported.csv) | Normalized scientific artifact (`sha256-052f3d3a7650d8dd-3e5f7135_agent-scientist_20261214T103053Z_4aed15_inkling_unreported.csv`) | `052f3d3a7650d8dd…` |
| [selection.csv](artifacts/sha256-d23ea2684a15dbff-bc803f2a_agent-scientist_20261214T103053Z_4aed15_inkling_unreported.csv) | Normalized scientific artifact (`sha256-d23ea2684a15dbff-bc803f2a_agent-scientist_20261214T103053Z_4aed15_inkling_unreported.csv`) | `d23ea2684a15dbff…` |
