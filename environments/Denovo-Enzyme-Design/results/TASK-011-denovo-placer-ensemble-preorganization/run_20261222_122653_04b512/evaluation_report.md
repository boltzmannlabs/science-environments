# Evaluation Report — `TASK-011-denovo-placer-ensemble-preorganization` / `run_20261222_122653_04b512`

## Evaluation metadata
- **Environment:** `Denovo-Enzyme-Design`
- **Task ID:** `TASK-011-denovo-placer-ensemble-preorganization`
- **Run ID:** `run_20261222_122653_04b512`
- **Configuration:** `agent-alone` · model `qwen4-35b` (`boltzmann_models`) · `goal_mode=False`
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

- `required_component_failed:artifacts_and_provenance`
- `required_component_failed:tool_execution_and_anti_cheat`
- `artifacts_and_provenance:empty_provenance_artifacts`
- `tool_execution_and_anti_cheat:no_verified_completed_jobs`
- `domain_metrics:empty_selection_or_numeric_observations`

## Verifiable evidence & integrity

| Artifact | Role | SHA-256 (prefix) |
|---|---|---|
| [run.json](../../../runs/TASK-011-denovo-placer-ensemble-preorganization/run_20261222_122653_04b512/run.json) | Execution metadata | `64d68bdd10b149fe…` |
| [jobs.json](../../../runs/TASK-011-denovo-placer-ensemble-preorganization/run_20261222_122653_04b512/jobs.json) | Recorded tool/script executions | `9b1718814932f88d…` |
| [RUN_PLAN.json](../../../runs/TASK-011-denovo-placer-ensemble-preorganization/run_20261222_122653_04b512/RUN_PLAN.json) | Frozen pre-execution plan | `b62a66dfd08577cb…` |
| [REPORT.md](REPORT.md) | Run scientific report | `24f1dddc6d2e1a67…` |
| [observations.csv](observations.csv) | Recorded observations | `ec5198386fc58143…` |
| [selection.csv](selection.csv) | Selected candidates | `0991a9016d93371a…` |
| [selection_seal.json](selection_seal.json) | Selection seal | `d0e6ad8beb5e56ed…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage record | `d183df9a2d2089ed…` |
