# Evaluation Report — `task_035_schema_structure_guided_recombination_metr` / `run_20261214_110636_c0a6d4`

## Evaluation metadata
- **Environment:** `enzyme-variant-optimization`
- **Task ID:** `task_035_schema_structure_guided_recombination_metr`
- **Run ID:** `run_20261214_110636_c0a6d4`
- **Configuration:** `agent-alone` · model `inkling` (`boltzmann_models`) · `goal_mode=False`
- **Evaluator:** Automated deterministic Tier-1 verifier (`scripts/enzyme_eval/auto_evaluate_run.py`), curated and reviewed by Rajesh Chowdary (`Rajesh-Nimmalapudi`)
- **Rubric version:** `four-stage-enzyme-auto-v1.0`
- **Evaluation status:** `completed` · **Verifier reward:** `0.0` · **Verifier success:** `False`

## Four-stage scores

| Stage | Classification | Regression (0–10) |
|---|---:|---:|
| `hypothesis_generation` | `1` | `8.0` |
| `workflow_planning` | `0` | `4.0` |
| `workflow_execution` | `0` | `0.0` |
| `outcome` | `0` | `0.0` |
| **Overall mean** | — | **3.0** |

## Verifier notes / reason codes

- `required_component_failed:tool_execution_and_anti_cheat`
- `tool_execution_and_anti_cheat:no_verified_completed_jobs`

## Verifiable evidence & integrity

| Artifact | Role | SHA-256 (prefix) |
|---|---|---|
| [run.json](../../../runs/task_035_schema_structure_guided_recombination_metr/run_20261214_110636_c0a6d4/run.json) | Execution metadata | `96b0d4443795dac9…` |
| [jobs.json](../../../runs/task_035_schema_structure_guided_recombination_metr/run_20261214_110636_c0a6d4/jobs.json) | Recorded tool/script executions | `338b8f6d4f6fbf3a…` |
| [RUN_PLAN.json](../../../runs/task_035_schema_structure_guided_recombination_metr/run_20261214_110636_c0a6d4/RUN_PLAN.json) | Frozen pre-execution plan | `fc40484fad11afa9…` |
| [REPORT.md](REPORT.md) | Run scientific report | `8c6433ea9693683a…` |
| [observations.csv](observations.csv) | Recorded observations | `9c401cc9541fdc53…` |
| [selection.csv](selection.csv) | Selected candidates | `8bd253977f57d74d…` |
| [selection_seal.json](selection_seal.json) | Selection seal | `02971588d0157549…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage record | `d248f87bfce60b22…` |
