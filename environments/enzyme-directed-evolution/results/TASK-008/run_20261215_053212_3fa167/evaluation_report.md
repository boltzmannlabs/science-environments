# Evaluation Report — `TASK-008` / `run_20261215_053212_3fa167`

## Evaluation metadata
- **Environment:** `enzyme-directed-evolution`
- **Task ID:** `TASK-008` ([task.md](../../../tasks/TASK-008-alpha-amylase-stain-removal-extrapolation/task.md))
- **Run ID:** `run_20261215_053212_3fa167`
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
| [run.json](../../../runs/TASK-008/run_20261215_053212_3fa167/run.json) | Execution metadata | `bbf3e138dddcee27…` |
| [jobs.json](../../../runs/TASK-008/run_20261215_053212_3fa167/jobs.json) | Recorded tool/script executions | `8da7569b4bafb78f…` |
| [RUN_PLAN.json](../../../runs/TASK-008/run_20261215_053212_3fa167/RUN_PLAN.json) | Frozen pre-execution plan | `9e9a09772f542554…` |
| [REPORT.md](REPORT.md) | Run scientific report | `b845219c8860d5a9…` |
| [selection_seal.json](selection_seal.json) | Selection seal | `01aac0d6fb9f54b0…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage record | `754a337148a3de70…` |
| [observations.csv](artifacts/sha256-6213e70468c05b16-3e5f7135_agent-scientist_20261215T053212Z_3fa167_inkling_unreported.csv) | Normalized scientific artifact (`sha256-6213e70468c05b16-3e5f7135_agent-scientist_20261215T053212Z_3fa167_inkling_unreported.csv`) | `6213e70468c05b16…` |
| [selection.csv](artifacts/sha256-f32eddf8cc50e655-bc803f2a_agent-scientist_20261215T053212Z_3fa167_inkling_unreported.csv) | Normalized scientific artifact (`sha256-f32eddf8cc50e655-bc803f2a_agent-scientist_20261215T053212Z_3fa167_inkling_unreported.csv`) | `f32eddf8cc50e655…` |
