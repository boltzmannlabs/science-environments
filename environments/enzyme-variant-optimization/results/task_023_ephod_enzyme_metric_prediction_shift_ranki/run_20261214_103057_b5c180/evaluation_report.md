# Evaluation Report — `task_023_ephod_enzyme_metric_prediction_shift_ranki` / `run_20261214_103057_b5c180`

## Evaluation metadata
- **Environment:** `enzyme-variant-optimization`
- **Task ID:** `task_023_ephod_enzyme_metric_prediction_shift_ranki`
- **Run ID:** `run_20261214_103057_b5c180`
- **Configuration:** `agent-alone` · model `inkling` (`boltzmann_models`) · `goal_mode=False`
- **Evaluator:** Automated deterministic Tier-1 verifier (`scripts/enzyme_eval/auto_evaluate_run.py`), curated and reviewed by Rajesh Chowdary (`Rajesh-Nimmalapudi`)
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
| [run.json](../../../runs/task_023_ephod_enzyme_metric_prediction_shift_ranki/run_20261214_103057_b5c180/run.json) | Execution metadata | `b0395925a35f677f…` |
| [jobs.json](../../../runs/task_023_ephod_enzyme_metric_prediction_shift_ranki/run_20261214_103057_b5c180/jobs.json) | Recorded tool/script executions | `98fd19e155b624eb…` |
| [RUN_PLAN.json](../../../runs/task_023_ephod_enzyme_metric_prediction_shift_ranki/run_20261214_103057_b5c180/RUN_PLAN.json) | Frozen pre-execution plan | `b1d7b0f905cbb859…` |
| [REPORT.md](REPORT.md) | Run scientific report | `13694f7b9b30a744…` |
| [observations.csv](observations.csv) | Recorded observations | `faf845b2d4588ef8…` |
| [selection.csv](selection.csv) | Selected candidates | `b22da23c3acdf9bf…` |
| [selection_seal.json](selection_seal.json) | Selection seal | `3ec88d60443015fb…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage record | `ec861b36edfe4ed7…` |
