# Evaluation Report — `task_013_enzyarena_zero_shot_vs_supervised_consensu` / `run_20261218_075456_157b0b`

## Evaluation metadata
- **Environment:** `enzyme-variant-optimization`
- **Task ID:** `task_013_enzyarena_zero_shot_vs_supervised_consensu`
- **Run ID:** `run_20261218_075456_157b0b`
- **Configuration:** `agent-with-specialist` · model `inkling` (`boltzmann_models`) · `goal_mode=False`
- **Evaluator:** Automated deterministic Tier-1 verifier (`scripts/enzyme_eval/auto_evaluate_run.py`), curated and reviewed by Rajesh Chowdary (`Rajesh-Nimmalapudi`)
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
| [run.json](../../../runs/task_013_enzyarena_zero_shot_vs_supervised_consensu/run_20261218_075456_157b0b/run.json) | Execution metadata | `a608bab0f3e3ab28…` |
| [jobs.json](../../../runs/task_013_enzyarena_zero_shot_vs_supervised_consensu/run_20261218_075456_157b0b/jobs.json) | Recorded tool/script executions | `39d74d0a9a4b9d5c…` |
| [RUN_PLAN.json](../../../runs/task_013_enzyarena_zero_shot_vs_supervised_consensu/run_20261218_075456_157b0b/RUN_PLAN.json) | Frozen pre-execution plan | `71f28eb4432f8afc…` |
| [REPORT.md](REPORT.md) | Run scientific report | `cd9960f58138d323…` |
| [observations.csv](observations.csv) | Recorded observations | `b02a03490a52f053…` |
| [selection.csv](selection.csv) | Selected candidates | `613c6b55c09b0a3b…` |
| [selection_seal.json](selection_seal.json) | Selection seal | `0e0b28662bcfe030…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage record | `91378aeeaded57be…` |
