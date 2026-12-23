# Evaluation Report — `efr_foldseek_remote_homolog_mining` / `run_20261218_075502_037208`

## Evaluation metadata
- **Environment:** `enzyme-function-and-retrosynthesis`
- **Task ID:** `efr_foldseek_remote_homolog_mining`
- **Run ID:** `run_20261218_075502_037208`
- **Configuration:** `agent-with-specialist` · model `inkling` (`boltzmann_models`) · `goal_mode=False`
- **Evaluator:** Automated deterministic Tier-1 verifier (`scripts/enzyme_eval/auto_evaluate_run.py`), curated and reviewed by Rajesh Chowdary (`Rajesh-Nimmalapudi`)
- **Rubric version:** `four-stage-enzyme-auto-v1.0`
- **Evaluation status:** `completed` · **Verifier reward:** `0.0` · **Verifier success:** `False`

## Four-stage scores

| Stage | Classification | Regression (0–10) |
|---|---:|---:|
| `hypothesis_generation` | `0` | `4.0` |
| `workflow_planning` | `1` | `7.0` |
| `workflow_execution` | `0` | `0.0` |
| `outcome` | `0` | `0.0` |
| **Overall mean** | — | **2.8** |

## Verifier notes / reason codes

- `required_component_failed:tool_execution_and_anti_cheat`
- `tool_execution_and_anti_cheat:no_verified_completed_jobs`

## Verifiable evidence & integrity

| Artifact | Role | SHA-256 (prefix) |
|---|---|---|
| [run.json](../../../runs/efr_foldseek_remote_homolog_mining/run_20261218_075502_037208/run.json) | Execution metadata | `3e199b198a5e8515…` |
| [jobs.json](../../../runs/efr_foldseek_remote_homolog_mining/run_20261218_075502_037208/jobs.json) | Recorded tool/script executions | `dc919d765cc620e0…` |
| [RUN_PLAN.json](../../../runs/efr_foldseek_remote_homolog_mining/run_20261218_075502_037208/RUN_PLAN.json) | Frozen pre-execution plan | `1cfd0fc7d5c4bc00…` |
| [REPORT.md](REPORT.md) | Run scientific report | `97b4e35c41e13c9d…` |
| [observations.csv](observations.csv) | Recorded observations | `4135dc99d3998218…` |
| [selection.csv](selection.csv) | Selected candidates | `855b1a482203f5a3…` |
| [selection_seal.json](selection_seal.json) | Selection seal | `47100a4a655acb42…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage record | `26adb9003a39cc14…` |
