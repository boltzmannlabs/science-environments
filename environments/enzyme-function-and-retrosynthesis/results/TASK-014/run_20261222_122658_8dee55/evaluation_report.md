# Evaluation Report — `TASK-014` / `run_20261222_122658_8dee55`

## Evaluation metadata
- **Environment:** `enzyme-function-and-retrosynthesis`
- **Task ID:** `TASK-014` ([task.md](../../../tasks/TASK-014-twilight-zone-remote-homolog-mining/task.md))
- **Run ID:** `run_20261222_122658_8dee55`
- **Configuration:** `agent-alone` · model `qwen4-35b` (`boltzmann_models`) · `goal_mode=False`
- **Evaluator:** Automated deterministic Tier-1 verifier (`scripts/enzyme_eval/auto_evaluate_run.py`), reviewed by Rajesh Chowdary (`Rajesh-Nimmalapudi`)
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

## Verifiable evidence & integrity

| Artifact | Role | SHA-256 (prefix) |
|---|---|---|
| [run.json](../../../runs/TASK-014/run_20261222_122658_8dee55/run.json) | Execution metadata | `1c40e4db608638af…` |
| [jobs.json](../../../runs/TASK-014/run_20261222_122658_8dee55/jobs.json) | Recorded tool/script executions | `6c09c838444006a2…` |
| [RUN_PLAN.json](../../../runs/TASK-014/run_20261222_122658_8dee55/RUN_PLAN.json) | Frozen pre-execution plan | `dc1d25d458a93244…` |
| [REPORT.md](REPORT.md) | Run scientific report | `72bf932b799b999b…` |
| [selection_seal.json](selection_seal.json) | Selection seal | `c227f42325e86099…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage record | `ba7a6f575b82076c…` |
| [observations.csv](artifacts/sha256-56e5ad5eb09167d3-3e5f7135_agent-scientist_20261222T122658Z_8dee55_qwen4-35b_unreported.csv) | Normalized scientific artifact (`sha256-56e5ad5eb09167d3-3e5f7135_agent-scientist_20261222T122658Z_8dee55_qwen4-35b_unreported.csv`) | `56e5ad5eb09167d3…` |
| [selection.csv](artifacts/sha256-5d5cd3edf5892f95-bc803f2a_agent-scientist_20261222T122658Z_8dee55_qwen4-35b_unreported.csv) | Normalized scientific artifact (`sha256-5d5cd3edf5892f95-bc803f2a_agent-scientist_20261222T122658Z_8dee55_qwen4-35b_unreported.csv`) | `5d5cd3edf5892f95…` |
