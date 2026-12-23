# Evaluation Report — `task_013_enzyarena_zero_shot_vs_supervised_consensu` / `run_20261214_103053_4aed15`

## Evaluation metadata
- **Environment:** `enzyme-variant-optimization`
- **Task ID:** `task_013_enzyarena_zero_shot_vs_supervised_consensu`
- **Run ID:** `run_20261214_103053_4aed15`
- **Configuration:** `agent-alone` · model `inkling` (`boltzmann_models`) · `goal_mode=False`
- **Evaluator:** Automated deterministic Tier-1 verifier (`scripts/enzyme_eval/auto_evaluate_run.py`), curated and reviewed by Rajesh Chowdary (`Rajesh-Nimmalapudi`)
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
| [run.json](../../../runs/task_013_enzyarena_zero_shot_vs_supervised_consensu/run_20261214_103053_4aed15/run.json) | Execution metadata | `c8d6e22d809a2662…` |
| [jobs.json](../../../runs/task_013_enzyarena_zero_shot_vs_supervised_consensu/run_20261214_103053_4aed15/jobs.json) | Recorded tool/script executions | `2542546d4909b21e…` |
| [RUN_PLAN.json](../../../runs/task_013_enzyarena_zero_shot_vs_supervised_consensu/run_20261214_103053_4aed15/RUN_PLAN.json) | Frozen pre-execution plan | `c08245bde55d960d…` |
| [REPORT.md](REPORT.md) | Run scientific report | `6c54256149de2cc8…` |
| [observations.csv](observations.csv) | Recorded observations | `052f3d3a7650d8dd…` |
| [selection.csv](selection.csv) | Selected candidates | `d23ea2684a15dbff…` |
| [selection_seal.json](selection_seal.json) | Selection seal | `fa6a56b2a7177484…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage record | `5a2639a81ee8d4c6…` |
