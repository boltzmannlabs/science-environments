# Evaluation Report — `TASK-004` / `run_20261218_075506_052b5e`

## Evaluation metadata
- **Environment:** `enzyme-cascade-and-pathways`
- **Task ID:** `TASK-004` ([task.md](../../../tasks/TASK-004-kred-gdh-microreactor-ode/task.md))
- **Run ID:** `run_20261218_075506_052b5e`
- **Configuration:** `agent-with-specialist` · model `inkling` (`boltzmann_models`) · `goal_mode=False`
- **Evaluator:** Automated deterministic Tier-1 verifier (`scripts/enzyme_eval/auto_evaluate_run.py`), reviewed by Rajesh Chowdary (`Rajesh-Nimmalapudi`)
- **Rubric version:** `four-stage-enzyme-auto-v1.0`
- **Evaluation status:** `completed` · **Verifier reward:** `0.6` · **Verifier success:** `False`

## Four-stage scores

| Stage | Classification | Regression (0–10) |
|---|---:|---:|
| `hypothesis_generation` | `1` | `7.0` |
| `workflow_planning` | `0` | `4.0` |
| `workflow_execution` | `1` | `8.0` |
| `outcome` | `0` | `6.0` |
| **Overall mean** | — | **6.2** |

## Verifier notes / reason codes

- `domain_metrics:unobserved_selected_candidate`

## Verifiable evidence & integrity

| Artifact | Role | SHA-256 (prefix) |
|---|---|---|
| [run.json](../../../runs/TASK-004/run_20261218_075506_052b5e/run.json) | Execution metadata | `8de8e34827f124d0…` |
| [jobs.json](../../../runs/TASK-004/run_20261218_075506_052b5e/jobs.json) | Recorded tool/script executions | `3979e1608df1637e…` |
| [RUN_PLAN.json](../../../runs/TASK-004/run_20261218_075506_052b5e/RUN_PLAN.json) | Frozen pre-execution plan | `54b274f12e349c71…` |
| [REPORT.md](REPORT.md) | Run scientific report | `a2f8ee767fffc4bb…` |
| [selection_seal.json](selection_seal.json) | Selection seal | `0e0fef04fe3d26d8…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage record | `6bbad86b61448a03…` |
| [observations.csv](artifacts/sha256-887005b4a54ca45f-3e5f7135_agent-scientist_20261218T075506Z_052b5e_inkling_unreported.csv) | Normalized scientific artifact (`sha256-887005b4a54ca45f-3e5f7135_agent-scientist_20261218T075506Z_052b5e_inkling_unreported.csv`) | `887005b4a54ca45f…` |
| [selection.csv](artifacts/sha256-1dc437a2636ea29a-bc803f2a_agent-scientist_20261218T075506Z_052b5e_inkling_unreported.csv) | Normalized scientific artifact (`sha256-1dc437a2636ea29a-bc803f2a_agent-scientist_20261218T075506Z_052b5e_inkling_unreported.csv`) | `1dc437a2636ea29a…` |
