# Evaluation Report — `TASK-024` / `run_20261218_075325_a22138`

## Evaluation metadata
- **Environment:** `enzyme-variant-optimization`
- **Task ID:** `TASK-024` ([task.md](../../../tasks/TASK-024-acid-resistance-point-mutation-design/task.md))
- **Run ID:** `run_20261218_075325_a22138`
- **Configuration:** `agent-alone` · model `inkling` (`boltzmann_models`) · `goal_mode=False`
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
| [run.json](../../../runs/TASK-024/run_20261218_075325_a22138/run.json) | Execution metadata | `5f027075f242324c…` |
| [jobs.json](../../../runs/TASK-024/run_20261218_075325_a22138/jobs.json) | Recorded tool/script executions | `0f213f2f202f64a2…` |
| [RUN_PLAN.json](../../../runs/TASK-024/run_20261218_075325_a22138/RUN_PLAN.json) | Frozen pre-execution plan | `bbfa3e77b591f948…` |
| [REPORT.md](REPORT.md) | Run scientific report | `e3385673161f46c0…` |
| [selection_seal.json](selection_seal.json) | Selection seal | `d890e17474575575…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage record | `18e2172ea5901b5d…` |
| [observations.csv](artifacts/sha256-5bcfefd7d3aa22ea-3e5f7135_agent-scientist_20261218T075325Z_a22138_inkling_unreported.csv) | Normalized scientific artifact (`sha256-5bcfefd7d3aa22ea-3e5f7135_agent-scientist_20261218T075325Z_a22138_inkling_unreported.csv`) | `5bcfefd7d3aa22ea…` |
| [selection.csv](artifacts/sha256-02de85605a6480ed-bc803f2a_agent-scientist_20261218T075325Z_a22138_inkling_unreported.csv) | Normalized scientific artifact (`sha256-02de85605a6480ed-bc803f2a_agent-scientist_20261218T075325Z_a22138_inkling_unreported.csv`) | `02de85605a6480ed…` |
