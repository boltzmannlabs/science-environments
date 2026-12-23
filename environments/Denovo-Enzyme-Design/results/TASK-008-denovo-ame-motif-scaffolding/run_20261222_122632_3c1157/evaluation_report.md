# Evaluation Report — `TASK-008-denovo-ame-motif-scaffolding` / `run_20261222_122632_3c1157`

## Evaluation metadata
- **Environment:** `Denovo-Enzyme-Design`
- **Task ID:** `TASK-008-denovo-ame-motif-scaffolding`
- **Run ID:** `run_20261222_122632_3c1157`
- **Configuration:** `agent-with-specialist` · model `inkling` (`boltzmann_models`) · `goal_mode=False`
- **Evaluator:** Automated deterministic Tier-1 verifier (`scripts/enzyme_eval/auto_evaluate_run.py`), curated and reviewed by Rajesh Chowdary (`Rajesh-Nimmalapudi`)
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
| [run.json](../../../runs/TASK-008-denovo-ame-motif-scaffolding/run_20261222_122632_3c1157/run.json) | Execution metadata | `e4aa1dc3d8c5f1bc…` |
| [jobs.json](../../../runs/TASK-008-denovo-ame-motif-scaffolding/run_20261222_122632_3c1157/jobs.json) | Recorded tool/script executions | `7c7f174fc172d691…` |
| [RUN_PLAN.json](../../../runs/TASK-008-denovo-ame-motif-scaffolding/run_20261222_122632_3c1157/RUN_PLAN.json) | Frozen pre-execution plan | `f6240598413d8d5c…` |
| [REPORT.md](REPORT.md) | Run scientific report | `01ee3516fb7ebf93…` |
| [observations.csv](observations.csv) | Recorded observations | `fe05c96484c0e6e6…` |
| [selection.csv](selection.csv) | Selected candidates | `777d080b640465d0…` |
| [selection_seal.json](selection_seal.json) | Selection seal | `631fc44dd414df83…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage record | `47c1566ea4e401cf…` |
