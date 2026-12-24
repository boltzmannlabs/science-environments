# Evaluation Report — `TASK-013` / `run_20261218_075456_157b0b`

## Evaluation metadata
- **Environment:** `enzyme-variant-optimization`
- **Task ID:** `TASK-013` ([task.md](../../../tasks/TASK-013-zero-shot-vs-supervised-kinetics/task.md))
- **Run ID:** `run_20261218_075456_157b0b`
- **Configuration:** `agent-with-specialist` · model `inkling` (`boltzmann_models`) · `goal_mode=False`
- **Evaluator:** Automated deterministic Tier-1 verifier (`scripts/enzyme_eval/auto_evaluate_run.py`), reviewed by Rajesh Chowdary (`Rajesh-Nimmalapudi`)
- **Rubric version:** `four-stage-enzyme-auto-v1.0`
- **Evaluation status:** `completed` · **Verifier reward:** `1.0` · **Verifier success:** `True`

## Four-stage scores

| Stage | Classification | Regression (0–10) |
|---|---:|---:|
| `hypothesis_generation` | `0` | `4.0` |
| `workflow_planning` | `1` | `7.0` |
| `workflow_execution` | `1` | `8.0` |
| `outcome` | `1` | `10.0` |
| **Overall mean** | — | **7.2** |

## Verifiable evidence & integrity

| Artifact | Role | SHA-256 (prefix) |
|---|---|---|
| [run.json](../../../runs/TASK-013/run_20261218_075456_157b0b/run.json) | Execution metadata | `96edbba45687c32e…` |
| [jobs.json](../../../runs/TASK-013/run_20261218_075456_157b0b/jobs.json) | Recorded tool/script executions | `39d74d0a9a4b9d5c…` |
| [RUN_PLAN.json](../../../runs/TASK-013/run_20261218_075456_157b0b/RUN_PLAN.json) | Frozen pre-execution plan | `71f28eb4432f8afc…` |
| [REPORT.md](REPORT.md) | Run scientific report | `cd9960f58138d323…` |
| [selection_seal.json](selection_seal.json) | Selection seal | `0e0b28662bcfe030…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage record | `c3f4491f75efdf3d…` |
| [observations.csv](artifacts/sha256-b02a03490a52f053-3e5f7135_agent-scientist_20261218T075456Z_157b0b_inkling_unreported.csv) | Normalized scientific artifact (`sha256-b02a03490a52f053-3e5f7135_agent-scientist_20261218T075456Z_157b0b_inkling_unreported.csv`) | `b02a03490a52f053…` |
| [selection.csv](artifacts/sha256-613c6b55c09b0a3b-bc803f2a_agent-scientist_20261218T075456Z_157b0b_inkling_unreported.csv) | Normalized scientific artifact (`sha256-613c6b55c09b0a3b-bc803f2a_agent-scientist_20261218T075456Z_157b0b_inkling_unreported.csv`) | `613c6b55c09b0a3b…` |
