# Evaluation Report — `TASK-013` / `run_20261215_053443_979559`

## Evaluation metadata
- **Environment:** `enzyme-cascade-and-pathways`
- **Task ID:** `TASK-013` ([task.md](../../../tasks/TASK-013-central-carbon-mdf-mg-uncertainty/task.md))
- **Run ID:** `run_20261215_053443_979559`
- **Configuration:** `agent-alone` · model `inkling` (`boltzmann_models`) · `goal_mode=False`
- **Evaluator:** Automated deterministic Tier-1 verifier (`scripts/enzyme_eval/auto_evaluate_run.py`), reviewed by Rajesh Chowdary (`Rajesh-Nimmalapudi`)
- **Rubric version:** `four-stage-enzyme-auto-v1.0`
- **Evaluation status:** `completed` · **Verifier reward:** `0.6` · **Verifier success:** `False`

## Four-stage scores

| Stage | Classification | Regression (0–10) |
|---|---:|---:|
| `hypothesis_generation` | `0` | `4.0` |
| `workflow_planning` | `0` | `4.0` |
| `workflow_execution` | `1` | `8.0` |
| `outcome` | `0` | `6.0` |
| **Overall mean** | — | **5.5** |

## Verifier notes / reason codes

- `domain_metrics:unobserved_selected_candidate`

## Verifiable evidence & integrity

| Artifact | Role | SHA-256 (prefix) |
|---|---|---|
| [run.json](../../../runs/TASK-013/run_20261215_053443_979559/run.json) | Execution metadata | `6c10ed70f61e447d…` |
| [jobs.json](../../../runs/TASK-013/run_20261215_053443_979559/jobs.json) | Recorded tool/script executions | `7c5cd23fab4aadac…` |
| [RUN_PLAN.json](../../../runs/TASK-013/run_20261215_053443_979559/RUN_PLAN.json) | Frozen pre-execution plan | `1863d5f335c09a70…` |
| [REPORT.md](REPORT.md) | Run scientific report | `6b544bd4a667874b…` |
| [selection_seal.json](selection_seal.json) | Selection seal | `b8bf782ed44d7438…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage record | `063218689f20f2bb…` |
| [observations.csv](artifacts/sha256-71aceada7844722a-3e5f7135_agent-scientist_20261215T053443Z_979559_inkling_unreported.csv) | Normalized scientific artifact (`sha256-71aceada7844722a-3e5f7135_agent-scientist_20261215T053443Z_979559_inkling_unreported.csv`) | `71aceada7844722a…` |
| [selection.csv](artifacts/sha256-ac93961aa6853647-bc803f2a_agent-scientist_20261215T053443Z_979559_inkling_unreported.csv) | Normalized scientific artifact (`sha256-ac93961aa6853647-bc803f2a_agent-scientist_20261215T053443Z_979559_inkling_unreported.csv`) | `ac93961aa6853647…` |
