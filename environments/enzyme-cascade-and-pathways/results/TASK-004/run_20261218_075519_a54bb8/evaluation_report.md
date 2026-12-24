# Evaluation Report — `TASK-004` / `run_20261218_075519_a54bb8`

## Evaluation metadata
- **Environment:** `enzyme-cascade-and-pathways`
- **Task ID:** `TASK-004` ([task.md](../../../tasks/TASK-004-kred-gdh-microreactor-ode/task.md))
- **Run ID:** `run_20261218_075519_a54bb8`
- **Configuration:** `agent-alone` · model `glm-5.4` (`boltzmann_models`) · `goal_mode=False`
- **Evaluator:** Automated deterministic Tier-1 verifier (`scripts/enzyme_eval/auto_evaluate_run.py`), reviewed by Rajesh Chowdary (`Rajesh-Nimmalapudi`)
- **Rubric version:** `four-stage-enzyme-auto-v1.0`
- **Evaluation status:** `completed` · **Verifier reward:** `0.6` · **Verifier success:** `False`

## Four-stage scores

| Stage | Classification | Regression (0–10) |
|---|---:|---:|
| `hypothesis_generation` | `0` | `5.0` |
| `workflow_planning` | `0` | `4.0` |
| `workflow_execution` | `1` | `8.0` |
| `outcome` | `0` | `6.0` |
| **Overall mean** | — | **5.8** |

## Verifier notes / reason codes

- `domain_metrics:unobserved_selected_candidate`

## Verifiable evidence & integrity

| Artifact | Role | SHA-256 (prefix) |
|---|---|---|
| [run.json](../../../runs/TASK-004/run_20261218_075519_a54bb8/run.json) | Execution metadata | `e3f4a5cc5d5e3572…` |
| [jobs.json](../../../runs/TASK-004/run_20261218_075519_a54bb8/jobs.json) | Recorded tool/script executions | `ca7da28f73b5be72…` |
| [RUN_PLAN.json](../../../runs/TASK-004/run_20261218_075519_a54bb8/RUN_PLAN.json) | Frozen pre-execution plan | `1c5d24f4070f48f2…` |
| [REPORT.md](REPORT.md) | Run scientific report | `2b51ae7252dc64f5…` |
| [selection_seal.json](selection_seal.json) | Selection seal | `034a868aa524d00e…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage record | `6a4e502074747187…` |
| [observations.csv](artifacts/sha256-83a6476b4f674dfe-3e5f7135_agent-scientist_20261218T075519Z_a54bb8_glm-5.4_unreported.csv) | Normalized scientific artifact (`sha256-83a6476b4f674dfe-3e5f7135_agent-scientist_20261218T075519Z_a54bb8_glm-5.4_unreported.csv`) | `83a6476b4f674dfe…` |
| [selection.csv](artifacts/sha256-e5c54500681b5213-bc803f2a_agent-scientist_20261218T075519Z_a54bb8_glm-5.4_unreported.csv) | Normalized scientific artifact (`sha256-e5c54500681b5213-bc803f2a_agent-scientist_20261218T075519Z_a54bb8_glm-5.4_unreported.csv`) | `e5c54500681b5213…` |
