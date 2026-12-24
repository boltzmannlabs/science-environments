# Evaluation Report — `TASK-031` / `run_20261214_103057_0c0799`

## Evaluation metadata
- **Environment:** `enzyme-variant-optimization`
- **Task ID:** `TASK-031` ([task.md](../../../tasks/TASK-031-structural-aggregation-patch-removal/task.md))
- **Run ID:** `run_20261214_103057_0c0799`
- **Configuration:** `agent-alone` · model `inkling` (`boltzmann_models`) · `goal_mode=False`
- **Evaluator:** Automated deterministic Tier-1 verifier (`scripts/enzyme_eval/auto_evaluate_run.py`), reviewed by Rajesh Chowdary (`Rajesh-Nimmalapudi`)
- **Rubric version:** `four-stage-enzyme-auto-v1.0`
- **Evaluation status:** `completed` · **Verifier reward:** `1.0` · **Verifier success:** `True`

## Four-stage scores

| Stage | Classification | Regression (0–10) |
|---|---:|---:|
| `hypothesis_generation` | `1` | `9.0` |
| `workflow_planning` | `0` | `4.0` |
| `workflow_execution` | `1` | `8.0` |
| `outcome` | `1` | `10.0` |
| **Overall mean** | — | **7.8** |

## Verifiable evidence & integrity

| Artifact | Role | SHA-256 (prefix) |
|---|---|---|
| [run.json](../../../runs/TASK-031/run_20261214_103057_0c0799/run.json) | Execution metadata | `e315df6777e1c176…` |
| [jobs.json](../../../runs/TASK-031/run_20261214_103057_0c0799/jobs.json) | Recorded tool/script executions | `5bd596efe999cdd8…` |
| [RUN_PLAN.json](../../../runs/TASK-031/run_20261214_103057_0c0799/RUN_PLAN.json) | Frozen pre-execution plan | `658edfa92abd62fe…` |
| [REPORT.md](REPORT.md) | Run scientific report | `9c37ad63d3f04c45…` |
| [selection_seal.json](selection_seal.json) | Selection seal | `066dedafdc418328…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage record | `36432e453a12e3fd…` |
| [observations.csv](artifacts/sha256-949ed22a9804a3d7-3e5f7135_agent-scientist_20261214T103057Z_0c0799_inkling_unreported.csv) | Normalized scientific artifact (`sha256-949ed22a9804a3d7-3e5f7135_agent-scientist_20261214T103057Z_0c0799_inkling_unreported.csv`) | `949ed22a9804a3d7…` |
| [selection.csv](artifacts/sha256-2a5d3b13b3388b5e-bc803f2a_agent-scientist_20261214T103057Z_0c0799_inkling_unreported.csv) | Normalized scientific artifact (`sha256-2a5d3b13b3388b5e-bc803f2a_agent-scientist_20261214T103057Z_0c0799_inkling_unreported.csv`) | `2a5d3b13b3388b5e…` |
