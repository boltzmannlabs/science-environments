# Evaluation Report — `TASK-014` / `run_20261214_131642_789122`

## Evaluation metadata
- **Environment:** `Denovo-Enzyme-Design`
- **Task ID:** `TASK-014` ([task.md](../../../tasks/TASK-014-sam-mtase-activation-barrier-evaluation/task.md))
- **Run ID:** `run_20261214_131642_789122`
- **Configuration:** `agent-alone` · model `inkling` (`boltzmann_models`) · `goal_mode=False`
- **Evaluator:** Automated deterministic Tier-1 verifier (`scripts/enzyme_eval/auto_evaluate_run.py`), reviewed by Rajesh Chowdary (`Rajesh-Nimmalapudi`)
- **Rubric version:** `four-stage-enzyme-auto-v1.0`
- **Evaluation status:** `blocked` · **Verifier reward:** `0.0` · **Verifier success:** `False`

## Four-stage scores

| Stage | Classification | Regression (0–10) |
|---|---:|---:|
| `hypothesis_generation` | `0` | `4.0` |
| `workflow_planning` | `1` | `7.0` |
| `workflow_execution` | `None` | `None` |
| `outcome` | `None` | `None` |
| **Overall mean** | — | **2.8** |

## Verifier notes / reason codes

- `required_component_failed:tool_execution_and_anti_cheat`
- `tool_execution_and_anti_cheat:no_verified_completed_jobs`
- `domain_metrics:empty_selection_or_numeric_observations`

## Verifiable evidence & integrity

| Artifact | Role | SHA-256 (prefix) |
|---|---|---|
| [run.json](../../../runs/TASK-014/run_20261214_131642_789122/run.json) | Execution metadata | `c73784433b498983…` |
| [jobs.json](../../../runs/TASK-014/run_20261214_131642_789122/jobs.json) | Recorded tool/script executions | `5930d8b8f0b6cb38…` |
| [RUN_PLAN.json](../../../runs/TASK-014/run_20261214_131642_789122/RUN_PLAN.json) | Frozen pre-execution plan | `1833793c9607b98c…` |
| [REPORT.md](REPORT.md) | Run scientific report | `c75efa268b5ced09…` |
| [selection_seal.json](selection_seal.json) | Selection seal | `09494e57be6a2b22…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage record | `9666469462c1f710…` |
| [observations.csv](artifacts/sha256-e815ddfddfb9f0ac-3e5f7135_agent-scientist_20261214T131642Z_789122_inkling_unreported.csv) | Normalized scientific artifact (`sha256-e815ddfddfb9f0ac-3e5f7135_agent-scientist_20261214T131642Z_789122_inkling_unreported.csv`) | `e815ddfddfb9f0ac…` |
| [selection.csv](artifacts/sha256-0991a9016d93371a-bc803f2a_agent-scientist_20261214T131642Z_789122_inkling_unreported.csv) | Normalized scientific artifact (`sha256-0991a9016d93371a-bc803f2a_agent-scientist_20261214T131642Z_789122_inkling_unreported.csv`) | `0991a9016d93371a…` |
