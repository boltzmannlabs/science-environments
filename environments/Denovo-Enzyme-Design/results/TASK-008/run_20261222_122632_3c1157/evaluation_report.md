# Evaluation Report — `TASK-008` / `run_20261222_122632_3c1157`

## Evaluation metadata
- **Environment:** `Denovo-Enzyme-Design`
- **Task ID:** `TASK-008` ([task.md](../../../tasks/TASK-008-ame-catalytic-motif-scaffolding/task.md))
- **Run ID:** `run_20261222_122632_3c1157`
- **Configuration:** `agent-with-specialist` · model `inkling` (`boltzmann_models`) · `goal_mode=False`
- **Evaluator:** Automated deterministic Tier-1 verifier (`scripts/enzyme_eval/auto_evaluate_run.py`), reviewed by Rajesh Chowdary (`Rajesh-Nimmalapudi`)
- **Rubric version:** `four-stage-enzyme-auto-v1.0`
- **Evaluation status:** `completed` · **Verifier reward:** `1.0` · **Verifier success:** `True`

## Four-stage scores

| Stage | Classification | Regression (0–10) |
|---|---:|---:|
| `hypothesis_generation` | `0` | `4.0` |
| `workflow_planning` | `0` | `4.0` |
| `workflow_execution` | `1` | `8.0` |
| `outcome` | `1` | `10.0` |
| **Overall mean** | — | **6.5** |

## Verifiable evidence & integrity

| Artifact | Role | SHA-256 (prefix) |
|---|---|---|
| [run.json](../../../runs/TASK-008/run_20261222_122632_3c1157/run.json) | Execution metadata | `7c70c238b054bf46…` |
| [jobs.json](../../../runs/TASK-008/run_20261222_122632_3c1157/jobs.json) | Recorded tool/script executions | `7c7f174fc172d691…` |
| [RUN_PLAN.json](../../../runs/TASK-008/run_20261222_122632_3c1157/RUN_PLAN.json) | Frozen pre-execution plan | `f6240598413d8d5c…` |
| [REPORT.md](REPORT.md) | Run scientific report | `01ee3516fb7ebf93…` |
| [selection_seal.json](selection_seal.json) | Selection seal | `631fc44dd414df83…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage record | `6d5bc3eda32559d1…` |
| [observations.csv](artifacts/sha256-fe05c96484c0e6e6-3e5f7135_agent-scientist_20261222T122632Z_3c1157_inkling_unreported.csv) | Normalized scientific artifact (`sha256-fe05c96484c0e6e6-3e5f7135_agent-scientist_20261222T122632Z_3c1157_inkling_unreported.csv`) | `fe05c96484c0e6e6…` |
| [selection.csv](artifacts/sha256-777d080b640465d0-bc803f2a_agent-scientist_20261222T122632Z_3c1157_inkling_unreported.csv) | Normalized scientific artifact (`sha256-777d080b640465d0-bc803f2a_agent-scientist_20261222T122632Z_3c1157_inkling_unreported.csv`) | `777d080b640465d0…` |
