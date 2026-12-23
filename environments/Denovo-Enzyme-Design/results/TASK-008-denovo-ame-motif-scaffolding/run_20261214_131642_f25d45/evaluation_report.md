# Evaluation Report — `TASK-008-denovo-ame-motif-scaffolding` / `run_20261214_131642_f25d45`

## Evaluation metadata
- **Environment:** `Denovo-Enzyme-Design`
- **Task ID:** `TASK-008-denovo-ame-motif-scaffolding`
- **Run ID:** `run_20261214_131642_f25d45`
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
| [run.json](../../../runs/TASK-008-denovo-ame-motif-scaffolding/run_20261214_131642_f25d45/run.json) | Execution metadata | `349d747fcfeaa9ab…` |
| [jobs.json](../../../runs/TASK-008-denovo-ame-motif-scaffolding/run_20261214_131642_f25d45/jobs.json) | Recorded tool/script executions | `cd65922197d03d42…` |
| [RUN_PLAN.json](../../../runs/TASK-008-denovo-ame-motif-scaffolding/run_20261214_131642_f25d45/RUN_PLAN.json) | Frozen pre-execution plan | `d00fc337fbd9f0a6…` |
| [REPORT.md](REPORT.md) | Run scientific report | `26f005e0c37f6b94…` |
| [observations.csv](observations.csv) | Recorded observations | `e815ddfddfb9f0ac…` |
| [selection.csv](selection.csv) | Selected candidates | `0991a9016d93371a…` |
| [selection_seal.json](selection_seal.json) | Selection seal | `f48c9dfa78eb276d…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage record | `086affcd6e1cad9a…` |
