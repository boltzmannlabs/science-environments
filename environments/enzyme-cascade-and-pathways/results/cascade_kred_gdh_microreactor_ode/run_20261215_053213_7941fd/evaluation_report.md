# Evaluation Report — `cascade_kred_gdh_microreactor_ode` / `run_20261215_053213_7941fd`

## Evaluation metadata
- **Environment:** `enzyme-cascade-and-pathways`
- **Task ID:** `cascade_kred_gdh_microreactor_ode`
- **Run ID:** `run_20261215_053213_7941fd`
- **Configuration:** `agent-alone` · model `inkling` (`boltzmann_models`) · `goal_mode=False`
- **Evaluator:** Automated deterministic Tier-1 verifier (`scripts/enzyme_eval/auto_evaluate_run.py`), curated and reviewed by Rajesh Chowdary (`Rajesh-Nimmalapudi`)
- **Rubric version:** `four-stage-enzyme-auto-v1.0`
- **Evaluation status:** `completed` · **Verifier reward:** `0.6` · **Verifier success:** `False`

## Four-stage scores

| Stage | Classification | Regression (0–10) |
|---|---:|---:|
| `hypothesis_generation` | `0` | `5.0` |
| `workflow_planning` | `1` | `7.0` |
| `workflow_execution` | `1` | `8.0` |
| `outcome` | `0` | `6.0` |
| **Overall mean** | — | **6.5** |

## Verifier notes / reason codes

- `domain_metrics:unobserved_selected_candidate`

## Verifiable evidence & integrity

| Artifact | Role | SHA-256 (prefix) |
|---|---|---|
| [run.json](../../../runs/cascade_kred_gdh_microreactor_ode/run_20261215_053213_7941fd/run.json) | Execution metadata | `e9fa6118b875a111…` |
| [jobs.json](../../../runs/cascade_kred_gdh_microreactor_ode/run_20261215_053213_7941fd/jobs.json) | Recorded tool/script executions | `db154e6114445a3e…` |
| [RUN_PLAN.json](../../../runs/cascade_kred_gdh_microreactor_ode/run_20261215_053213_7941fd/RUN_PLAN.json) | Frozen pre-execution plan | `8c54c28365471e13…` |
| [REPORT.md](REPORT.md) | Run scientific report | `e3de78f292a8311c…` |
| [observations.csv](observations.csv) | Recorded observations | `824df7d040f2d4d3…` |
| [selection.csv](selection.csv) | Selected candidates | `7f2e2e1292076fc1…` |
| [selection_seal.json](selection_seal.json) | Selection seal | `e62f77e9a99890ac…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage record | `36c9b07c7b6532dd…` |
