# Evaluation Report — `TASK-004` / `run_20261215_053212_802006`

## Evaluation metadata
- **Environment:** `enzyme-directed-evolution`
- **Task ID:** `TASK-004` ([task.md](../../../tasks/TASK-004-tem1-low-n-fitness-regression/task.md))
- **Run ID:** `run_20261215_053212_802006`
- **Configuration:** `agent-alone` · model `inkling` (`boltzmann_models`) · `goal_mode=False`
- **Evaluator:** Automated deterministic Tier-1 verifier (`scripts/enzyme_eval/auto_evaluate_run.py`), reviewed by Rajesh Chowdary (`Rajesh-Nimmalapudi`)
- **Rubric version:** `four-stage-enzyme-auto-v1.0`
- **Evaluation status:** `completed` · **Verifier reward:** `1.0` · **Verifier success:** `True`

## Four-stage scores

| Stage | Classification | Regression (0–10) |
|---|---:|---:|
| `hypothesis_generation` | `0` | `6.0` |
| `workflow_planning` | `0` | `4.0` |
| `workflow_execution` | `1` | `8.0` |
| `outcome` | `1` | `10.0` |
| **Overall mean** | — | **7.0** |

## Verifiable evidence & integrity

| Artifact | Role | SHA-256 (prefix) |
|---|---|---|
| [run.json](../../../runs/TASK-004/run_20261215_053212_802006/run.json) | Execution metadata | `71ae65669a4171f4…` |
| [jobs.json](../../../runs/TASK-004/run_20261215_053212_802006/jobs.json) | Recorded tool/script executions | `e1ce8a2bfca362ad…` |
| [RUN_PLAN.json](../../../runs/TASK-004/run_20261215_053212_802006/RUN_PLAN.json) | Frozen pre-execution plan | `1677de57b741d2ec…` |
| [REPORT.md](REPORT.md) | Run scientific report | `8158599982941ec7…` |
| [selection_seal.json](selection_seal.json) | Selection seal | `31d1dd3d7ab816d2…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage record | `f4a0a3ec20262b1e…` |
| [observations.csv](artifacts/sha256-dfbc3313d42b42f0-3e5f7135_agent-scientist_20261215T053212Z_802006_inkling_unreported.csv) | Normalized scientific artifact (`sha256-dfbc3313d42b42f0-3e5f7135_agent-scientist_20261215T053212Z_802006_inkling_unreported.csv`) | `dfbc3313d42b42f0…` |
| [selection.csv](artifacts/sha256-48f204fa36804a0d-bc803f2a_agent-scientist_20261215T053212Z_802006_inkling_unreported.csv) | Normalized scientific artifact (`sha256-48f204fa36804a0d-bc803f2a_agent-scientist_20261215T053212Z_802006_inkling_unreported.csv`) | `48f204fa36804a0d…` |
