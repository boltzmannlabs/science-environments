# Evaluation Report — `TASK-009` / `run_20261215_053212_1862b2`

## Evaluation metadata
- **Environment:** `enzyme-directed-evolution`
- **Task ID:** `TASK-009` ([task.md](../../../tasks/TASK-009-srired-microfluidic-library-extrapolation/task.md))
- **Run ID:** `run_20261215_053212_1862b2`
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
| [run.json](../../../runs/TASK-009/run_20261215_053212_1862b2/run.json) | Execution metadata | `919219d975437a4f…` |
| [jobs.json](../../../runs/TASK-009/run_20261215_053212_1862b2/jobs.json) | Recorded tool/script executions | `2b34f5ab8f525b3e…` |
| [RUN_PLAN.json](../../../runs/TASK-009/run_20261215_053212_1862b2/RUN_PLAN.json) | Frozen pre-execution plan | `b20de786d7822ea9…` |
| [REPORT.md](REPORT.md) | Run scientific report | `edf24090b7f8f160…` |
| [selection_seal.json](selection_seal.json) | Selection seal | `6a3b67da305d1b97…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage record | `7c444942868c0e11…` |
| [observations.csv](artifacts/sha256-5519243aff991bea-3e5f7135_agent-scientist_20261215T053212Z_1862b2_inkling_unreported.csv) | Normalized scientific artifact (`sha256-5519243aff991bea-3e5f7135_agent-scientist_20261215T053212Z_1862b2_inkling_unreported.csv`) | `5519243aff991bea…` |
| [selection.csv](artifacts/sha256-706486891ea93771-bc803f2a_agent-scientist_20261215T053212Z_1862b2_inkling_unreported.csv) | Normalized scientific artifact (`sha256-706486891ea93771-bc803f2a_agent-scientist_20261215T053212Z_1862b2_inkling_unreported.csv`) | `706486891ea93771…` |
