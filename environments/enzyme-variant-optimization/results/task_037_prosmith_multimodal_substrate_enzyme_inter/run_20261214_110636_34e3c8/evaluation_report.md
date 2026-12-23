# Evaluation Report — `task_037_prosmith_multimodal_substrate_enzyme_inter` / `run_20261214_110636_34e3c8`

## Evaluation metadata
- **Environment:** `enzyme-variant-optimization`
- **Task ID:** `task_037_prosmith_multimodal_substrate_enzyme_inter`
- **Run ID:** `run_20261214_110636_34e3c8`
- **Configuration:** `agent-alone` · model `inkling` (`boltzmann_models`) · `goal_mode=False`
- **Evaluator:** Automated deterministic Tier-1 verifier (`scripts/enzyme_eval/auto_evaluate_run.py`), curated and reviewed by Rajesh Chowdary (`Rajesh-Nimmalapudi`)
- **Rubric version:** `four-stage-enzyme-auto-v1.0`
- **Evaluation status:** `completed` · **Verifier reward:** `0.0` · **Verifier success:** `False`

## Four-stage scores

| Stage | Classification | Regression (0–10) |
|---|---:|---:|
| `hypothesis_generation` | `0` | `4.0` |
| `workflow_planning` | `0` | `4.0` |
| `workflow_execution` | `0` | `0.0` |
| `outcome` | `0` | `0.0` |
| **Overall mean** | — | **2.0** |

## Verifier notes / reason codes

- `required_component_failed:tool_execution_and_anti_cheat`
- `tool_execution_and_anti_cheat:no_verified_completed_jobs`
- `domain_metrics:empty_selection_or_numeric_observations`

## Verifiable evidence & integrity

| Artifact | Role | SHA-256 (prefix) |
|---|---|---|
| [run.json](../../../runs/task_037_prosmith_multimodal_substrate_enzyme_inter/run_20261214_110636_34e3c8/run.json) | Execution metadata | `9ada0f8049265154…` |
| [jobs.json](../../../runs/task_037_prosmith_multimodal_substrate_enzyme_inter/run_20261214_110636_34e3c8/jobs.json) | Recorded tool/script executions | `3e45ef209eab1c12…` |
| [RUN_PLAN.json](../../../runs/task_037_prosmith_multimodal_substrate_enzyme_inter/run_20261214_110636_34e3c8/RUN_PLAN.json) | Frozen pre-execution plan | `7b2f00f9cf6f8344…` |
| [REPORT.md](REPORT.md) | Run scientific report | `bad71d45d22e0f33…` |
| [observations.csv](observations.csv) | Recorded observations | `6efda15f7882e6fa…` |
| [selection.csv](selection.csv) | Selected candidates | `16d352ebcad822e2…` |
| [selection_seal.json](selection_seal.json) | Selection seal | `e54593b90ebd1dae…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage record | `bb2939d383cdb6cb…` |
