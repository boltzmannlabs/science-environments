# Evaluation Report — `TASK-009` / `run_20261214_131642_efc352`

## Evaluation metadata
- **Environment:** `Denovo-Enzyme-Design`
- **Task ID:** `TASK-009` ([task.md](../../../tasks/TASK-009-standardized-motif-scaffolding-novelty/task.md))
- **Run ID:** `run_20261214_131642_efc352`
- **Configuration:** `agent-alone` · model `inkling` (`boltzmann_models`) · `goal_mode=False`
- **Evaluator:** Automated deterministic Tier-1 verifier (`scripts/enzyme_eval/auto_evaluate_run.py`), reviewed by Rajesh Chowdary (`Rajesh-Nimmalapudi`)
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
| [run.json](../../../runs/TASK-009/run_20261214_131642_efc352/run.json) | Execution metadata | `6b11b73eb3246e8b…` |
| [jobs.json](../../../runs/TASK-009/run_20261214_131642_efc352/jobs.json) | Recorded tool/script executions | `358aa4b2de45e345…` |
| [RUN_PLAN.json](../../../runs/TASK-009/run_20261214_131642_efc352/RUN_PLAN.json) | Frozen pre-execution plan | `6554c837931390d5…` |
| [REPORT.md](REPORT.md) | Run scientific report | `de8f954506ec626e…` |
| [selection_seal.json](selection_seal.json) | Selection seal | `a3d129dcc9a02e28…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage record | `358efe2c47a4318a…` |
| [observations.csv](artifacts/sha256-59bf2939d4aba3dd-3e5f7135_agent-scientist_20261214T131642Z_efc352_inkling_unreported.csv) | Normalized scientific artifact (`sha256-59bf2939d4aba3dd-3e5f7135_agent-scientist_20261214T131642Z_efc352_inkling_unreported.csv`) | `59bf2939d4aba3dd…` |
| [selection.csv](artifacts/sha256-0991a9016d93371a-bc803f2a_agent-scientist_20261214T131642Z_efc352_inkling_unreported.csv) | Normalized scientific artifact (`sha256-0991a9016d93371a-bc803f2a_agent-scientist_20261214T131642Z_efc352_inkling_unreported.csv`) | `0991a9016d93371a…` |
