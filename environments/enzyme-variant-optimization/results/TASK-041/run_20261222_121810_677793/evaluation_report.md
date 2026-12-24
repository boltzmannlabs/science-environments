# Evaluation Report — `TASK-041` / `run_20261222_121810_677793`

## Evaluation metadata
- **Environment:** `enzyme-variant-optimization`
- **Task ID:** `TASK-041` ([task.md](../../../tasks/TASK-041-nadph-cofactor-specificity-reversal/task.md))
- **Run ID:** `run_20261222_121810_677793`
- **Configuration:** `agent-alone` · model `inkling` (`boltzmann_models`) · `goal_mode=False`
- **Evaluator:** Automated deterministic Tier-1 verifier (`scripts/enzyme_eval/auto_evaluate_run.py`), reviewed by Rajesh Chowdary (`Rajesh-Nimmalapudi`)
- **Rubric version:** `four-stage-enzyme-auto-v1.0`
- **Evaluation status:** `completed` · **Verifier reward:** `1.0` · **Verifier success:** `True`

## Four-stage scores

| Stage | Classification | Regression (0–10) |
|---|---:|---:|
| `hypothesis_generation` | `1` | `7.0` |
| `workflow_planning` | `1` | `7.0` |
| `workflow_execution` | `1` | `8.0` |
| `outcome` | `1` | `10.0` |
| **Overall mean** | — | **8.0** |

## Verifiable evidence & integrity

| Artifact | Role | SHA-256 (prefix) |
|---|---|---|
| [run.json](../../../runs/TASK-041/run_20261222_121810_677793/run.json) | Execution metadata | `5e5d97f0290f569a…` |
| [jobs.json](../../../runs/TASK-041/run_20261222_121810_677793/jobs.json) | Recorded tool/script executions | `62af4a09f5ddf758…` |
| [RUN_PLAN.json](../../../runs/TASK-041/run_20261222_121810_677793/RUN_PLAN.json) | Frozen pre-execution plan | `e73f84928d045fc5…` |
| [REPORT.md](REPORT.md) | Run scientific report | `9d17db46b492b69f…` |
| [selection_seal.json](selection_seal.json) | Selection seal | `f6bbcd0e344d0ba8…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage record | `557f9c67a2cb23e6…` |
| [observations.csv](artifacts/sha256-402f66f32bbc473f-3e5f7135_agent-scientist_20261222T121810Z_677793_inkling_unreported.csv) | Normalized scientific artifact (`sha256-402f66f32bbc473f-3e5f7135_agent-scientist_20261222T121810Z_677793_inkling_unreported.csv`) | `402f66f32bbc473f…` |
| [selection.csv](artifacts/sha256-6f78a0349737f29e-bc803f2a_agent-scientist_20261222T121810Z_677793_inkling_unreported.csv) | Normalized scientific artifact (`sha256-6f78a0349737f29e-bc803f2a_agent-scientist_20261222T121810Z_677793_inkling_unreported.csv`) | `6f78a0349737f29e…` |
