# Evaluation Report — `TASK-011` / `run_20261218_075513_60e380`

## Evaluation metadata
- **Environment:** `Denovo-Enzyme-Design`
- **Task ID:** `TASK-011` ([task.md](../../../tasks/TASK-011-active-site-ensemble-preorganization/task.md))
- **Run ID:** `run_20261218_075513_60e380`
- **Configuration:** `agent-alone` · model `glm-5.4` (`boltzmann_models`) · `goal_mode=False`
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
- `domain_metrics:empty_selection_or_numeric_observations`

## Verifiable evidence & integrity

| Artifact | Role | SHA-256 (prefix) |
|---|---|---|
| [run.json](../../../runs/TASK-011/run_20261218_075513_60e380/run.json) | Execution metadata | `05e85d74f7fa3805…` |
| [jobs.json](../../../runs/TASK-011/run_20261218_075513_60e380/jobs.json) | Recorded tool/script executions | `6c469b162302fb32…` |
| [RUN_PLAN.json](../../../runs/TASK-011/run_20261218_075513_60e380/RUN_PLAN.json) | Frozen pre-execution plan | `3c8d147268ff4197…` |
| [REPORT.md](REPORT.md) | Run scientific report | `526452ca79be6803…` |
| [selection_seal.json](selection_seal.json) | Selection seal | `11bfed5173f208d2…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage record | `2470d0858d954053…` |
| [observations.csv](artifacts/sha256-ae93e9e0a2e338ed-3e5f7135_agent-scientist_20261218T075513Z_60e380_glm-5.4_unreported.csv) | Normalized scientific artifact (`sha256-ae93e9e0a2e338ed-3e5f7135_agent-scientist_20261218T075513Z_60e380_glm-5.4_unreported.csv`) | `ae93e9e0a2e338ed…` |
| [selection.csv](artifacts/sha256-0991a9016d93371a-bc803f2a_agent-scientist_20261218T075513Z_60e380_glm-5.4_unreported.csv) | Normalized scientific artifact (`sha256-0991a9016d93371a-bc803f2a_agent-scientist_20261218T075513Z_60e380_glm-5.4_unreported.csv`) | `0991a9016d93371a…` |
