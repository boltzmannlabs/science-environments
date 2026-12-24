# Evaluation Report — `TASK-011` / `run_20261218_075334_8a94f9`

## Evaluation metadata
- **Environment:** `enzyme-function-and-retrosynthesis`
- **Task ID:** `TASK-011` ([task.md](../../../tasks/TASK-011-nonnative-substrate-enzyme-ranking/task.md))
- **Run ID:** `run_20261218_075334_8a94f9`
- **Configuration:** `agent-alone` · model `inkling` (`boltzmann_models`) · `goal_mode=False`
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
| [run.json](../../../runs/TASK-011/run_20261218_075334_8a94f9/run.json) | Execution metadata | `2fca5056dd278217…` |
| [jobs.json](../../../runs/TASK-011/run_20261218_075334_8a94f9/jobs.json) | Recorded tool/script executions | `530927adac79e8b7…` |
| [RUN_PLAN.json](../../../runs/TASK-011/run_20261218_075334_8a94f9/RUN_PLAN.json) | Frozen pre-execution plan | `0fdc6daba3cd835c…` |
| [REPORT.md](REPORT.md) | Run scientific report | `ea06a78a5d62c3bb…` |
| [selection_seal.json](selection_seal.json) | Selection seal | `88ee790a2f4a9d83…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage record | `729a27a8ad387794…` |
| [observations.csv](artifacts/sha256-5f5cc60c99a4393f-3e5f7135_agent-scientist_20261218T075334Z_8a94f9_inkling_unreported.csv) | Normalized scientific artifact (`sha256-5f5cc60c99a4393f-3e5f7135_agent-scientist_20261218T075334Z_8a94f9_inkling_unreported.csv`) | `5f5cc60c99a4393f…` |
| [selection.csv](artifacts/sha256-f948840971864127-bc803f2a_agent-scientist_20261218T075334Z_8a94f9_inkling_unreported.csv) | Normalized scientific artifact (`sha256-f948840971864127-bc803f2a_agent-scientist_20261218T075334Z_8a94f9_inkling_unreported.csv`) | `f948840971864127…` |
