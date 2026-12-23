# Evaluation Report — `task_013_enzyarena_zero_shot_vs_supervised_consensu` / `run_20261222_130449_2a5d0f`

## Evaluation metadata
- **Environment:** `enzyme-variant-optimization`
- **Task ID:** `task_013_enzyarena_zero_shot_vs_supervised_consensu`
- **Run ID:** `run_20261222_130449_2a5d0f`
- **Configuration:** `agent-alone` · model `inkling` (`boltzmann_models`) · `goal_mode=True`
- **Evaluator:** Automated deterministic Tier-1 verifier (`scripts/enzyme_eval/auto_evaluate_run.py`), curated and reviewed by Rajesh Chowdary (`Rajesh-Nimmalapudi`)
- **Rubric version:** `four-stage-enzyme-auto-v1.0`
- **Evaluation status:** `completed` · **Verifier reward:** `0.0` · **Verifier success:** `False`

## Four-stage scores

| Stage | Classification | Regression (0–10) |
|---|---:|---:|
| `hypothesis_generation` | `0` | `4.0` |
| `workflow_planning` | `1` | `7.0` |
| `workflow_execution` | `1` | `8.0` |
| `outcome` | `0` | `0.0` |
| **Overall mean** | — | **4.8** |

## Verifier notes / reason codes

- `required_component_failed:artifacts_and_provenance`
- `artifacts_and_provenance:empty_provenance_artifacts`

## Verifiable evidence & integrity

| Artifact | Role | SHA-256 (prefix) |
|---|---|---|
| [run.json](../../../runs/task_013_enzyarena_zero_shot_vs_supervised_consensu/run_20261222_130449_2a5d0f/run.json) | Execution metadata | `3edf34c92aa5dd02…` |
| [jobs.json](../../../runs/task_013_enzyarena_zero_shot_vs_supervised_consensu/run_20261222_130449_2a5d0f/jobs.json) | Recorded tool/script executions | `0565e47e604c30a3…` |
| [RUN_PLAN.json](../../../runs/task_013_enzyarena_zero_shot_vs_supervised_consensu/run_20261222_130449_2a5d0f/RUN_PLAN.json) | Frozen pre-execution plan | `b57a90aac86f4ffe…` |
| [REPORT.md](REPORT.md) | Run scientific report | `cf548020fb9017f1…` |
| [observations.csv](observations.csv) | Recorded observations | `31e17d1850c5fa78…` |
| [selection.csv](selection.csv) | Selected candidates | `326cffacec6241b7…` |
| [selection_seal.json](selection_seal.json) | Selection seal | `3ca7860803f9b0a3…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage record | `13763beb89e6e72f…` |
