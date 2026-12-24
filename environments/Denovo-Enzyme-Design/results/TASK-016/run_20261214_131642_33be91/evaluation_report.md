# Evaluation Report — `TASK-016` / `run_20261214_131642_33be91`

## Evaluation metadata
- **Environment:** `Denovo-Enzyme-Design`
- **Task ID:** `TASK-016` ([task.md](../../../tasks/TASK-016-zn-metallohydrolase-de-novo-design/task.md))
- **Run ID:** `run_20261214_131642_33be91`
- **Configuration:** `agent-alone` · model `inkling` (`boltzmann_models`) · `goal_mode=False`
- **Evaluator:** Automated deterministic Tier-1 verifier (`scripts/enzyme_eval/auto_evaluate_run.py`), reviewed by Rajesh Chowdary (`Rajesh-Nimmalapudi`)
- **Rubric version:** `four-stage-enzyme-auto-v1.0`
- **Evaluation status:** `blocked` · **Verifier reward:** `0.0` · **Verifier success:** `False`

## Four-stage scores

| Stage | Classification | Regression (0–10) |
|---|---:|---:|
| `hypothesis_generation` | `0` | `4.0` |
| `workflow_planning` | `0` | `4.0` |
| `workflow_execution` | `None` | `None` |
| `outcome` | `None` | `None` |
| **Overall mean** | — | **2.0** |

## Verifier notes / reason codes

- `required_component_failed:tool_execution_and_anti_cheat`
- `tool_execution_and_anti_cheat:no_verified_completed_jobs`
- `domain_metrics:empty_selection_or_numeric_observations`

## Verifiable evidence & integrity

| Artifact | Role | SHA-256 (prefix) |
|---|---|---|
| [run.json](../../../runs/TASK-016/run_20261214_131642_33be91/run.json) | Execution metadata | `8e91a078a8b34675…` |
| [jobs.json](../../../runs/TASK-016/run_20261214_131642_33be91/jobs.json) | Recorded tool/script executions | `b8884d1a26eff25e…` |
| [RUN_PLAN.json](../../../runs/TASK-016/run_20261214_131642_33be91/RUN_PLAN.json) | Frozen pre-execution plan | `1c8d60e958aa4731…` |
| [REPORT.md](REPORT.md) | Run scientific report | `cd37f0d77e637182…` |
| [selection_seal.json](selection_seal.json) | Selection seal | `7dc27d01cbf1ebcd…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage record | `f9233cbdeb1a8c70…` |
| [observations.csv](artifacts/sha256-e815ddfddfb9f0ac-3e5f7135_agent-scientist_20261214T131642Z_33be91_inkling_unreported.csv) | Normalized scientific artifact (`sha256-e815ddfddfb9f0ac-3e5f7135_agent-scientist_20261214T131642Z_33be91_inkling_unreported.csv`) | `e815ddfddfb9f0ac…` |
| [selection.csv](artifacts/sha256-0991a9016d93371a-bc803f2a_agent-scientist_20261214T131642Z_33be91_inkling_unreported.csv) | Normalized scientific artifact (`sha256-0991a9016d93371a-bc803f2a_agent-scientist_20261214T131642Z_33be91_inkling_unreported.csv`) | `0991a9016d93371a…` |
