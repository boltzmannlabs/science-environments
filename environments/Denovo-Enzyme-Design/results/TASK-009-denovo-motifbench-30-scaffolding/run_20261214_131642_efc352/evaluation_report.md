# Evaluation Report — `TASK-009-denovo-motifbench-30-scaffolding` / `run_20261214_131642_efc352`

## Evaluation metadata
- **Environment:** `Denovo-Enzyme-Design`
- **Task ID:** `TASK-009-denovo-motifbench-30-scaffolding`
- **Run ID:** `run_20261214_131642_efc352`
- **Configuration:** `agent-alone` · model `inkling` (`boltzmann_models`) · `goal_mode=False`
- **Evaluator:** Automated deterministic Tier-1 verifier (`scripts/enzyme_eval/auto_evaluate_run.py`), curated and reviewed by Rajesh Chowdary (`Rajesh-Nimmalapudi`)
- **Rubric version:** `four-stage-enzyme-auto-v1.0`
- **Evaluation status:** `completed` · **Verifier reward:** `0.0` · **Verifier success:** `False`

## Four-stage scores

| Stage | Classification | Regression (0–10) |
|---|---:|---:|
| `hypothesis_generation` | `0` | `4.0` |
| `workflow_planning` | `0` | `4.0` |
| `workflow_execution` | `0` | `3.0` |
| `outcome` | `0` | `0.0` |
| **Overall mean** | — | **2.8** |

## Verifier notes / reason codes

- `required_component_failed:tool_execution_and_anti_cheat`
- `tool_execution_and_anti_cheat:empty_selection_csv`
- `domain_metrics:empty_selection_or_numeric_observations`

## Verifiable evidence & integrity

| Artifact | Role | SHA-256 (prefix) |
|---|---|---|
| [run.json](../../../runs/TASK-009-denovo-motifbench-30-scaffolding/run_20261214_131642_efc352/run.json) | Execution metadata | `13f562081c81fb55…` |
| [jobs.json](../../../runs/TASK-009-denovo-motifbench-30-scaffolding/run_20261214_131642_efc352/jobs.json) | Recorded tool/script executions | `358aa4b2de45e345…` |
| [RUN_PLAN.json](../../../runs/TASK-009-denovo-motifbench-30-scaffolding/run_20261214_131642_efc352/RUN_PLAN.json) | Frozen pre-execution plan | `6554c837931390d5…` |
| [REPORT.md](REPORT.md) | Run scientific report | `de8f954506ec626e…` |
| [observations.csv](observations.csv) | Recorded observations | `59bf2939d4aba3dd…` |
| [selection.csv](selection.csv) | Selected candidates | `0991a9016d93371a…` |
| [selection_seal.json](selection_seal.json) | Selection seal | `a3d129dcc9a02e28…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage record | `a6ec3f30e4edcf4e…` |
