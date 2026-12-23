# Evaluation Report — `TASK-011-denovo-placer-ensemble-preorganization` / `run_20261218_075513_60e380`

## Evaluation metadata
- **Environment:** `Denovo-Enzyme-Design`
- **Task ID:** `TASK-011-denovo-placer-ensemble-preorganization`
- **Run ID:** `run_20261218_075513_60e380`
- **Configuration:** `agent-alone` · model `glm-5.4` (`boltzmann_models`) · `goal_mode=False`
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
| [run.json](../../../runs/TASK-011-denovo-placer-ensemble-preorganization/run_20261218_075513_60e380/run.json) | Execution metadata | `0c6f7431c93b682a…` |
| [jobs.json](../../../runs/TASK-011-denovo-placer-ensemble-preorganization/run_20261218_075513_60e380/jobs.json) | Recorded tool/script executions | `6c469b162302fb32…` |
| [RUN_PLAN.json](../../../runs/TASK-011-denovo-placer-ensemble-preorganization/run_20261218_075513_60e380/RUN_PLAN.json) | Frozen pre-execution plan | `3c8d147268ff4197…` |
| [REPORT.md](REPORT.md) | Run scientific report | `526452ca79be6803…` |
| [observations.csv](observations.csv) | Recorded observations | `ae93e9e0a2e338ed…` |
| [selection.csv](selection.csv) | Selected candidates | `0991a9016d93371a…` |
| [selection_seal.json](selection_seal.json) | Selection seal | `11bfed5173f208d2…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage record | `3c5093bc24f2b1a7…` |
