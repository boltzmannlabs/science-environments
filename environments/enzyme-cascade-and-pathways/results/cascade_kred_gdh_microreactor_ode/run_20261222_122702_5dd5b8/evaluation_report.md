# Evaluation Report — `cascade_kred_gdh_microreactor_ode` / `run_20261222_122702_5dd5b8`

## Evaluation metadata
- **Environment:** `enzyme-cascade-and-pathways`
- **Task ID:** `cascade_kred_gdh_microreactor_ode`
- **Run ID:** `run_20261222_122702_5dd5b8`
- **Configuration:** `agent-alone` · model `qwen4-35b` (`boltzmann_models`) · `goal_mode=False`
- **Evaluator:** Automated deterministic Tier-1 verifier (`scripts/enzyme_eval/auto_evaluate_run.py`), curated and reviewed by Rajesh Chowdary (`Rajesh-Nimmalapudi`)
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
| [run.json](../../../runs/cascade_kred_gdh_microreactor_ode/run_20261222_122702_5dd5b8/run.json) | Execution metadata | `11b936e345a25a88…` |
| [jobs.json](../../../runs/cascade_kred_gdh_microreactor_ode/run_20261222_122702_5dd5b8/jobs.json) | Recorded tool/script executions | `e2fac42752fc2271…` |
| [RUN_PLAN.json](../../../runs/cascade_kred_gdh_microreactor_ode/run_20261222_122702_5dd5b8/RUN_PLAN.json) | Frozen pre-execution plan | `b81f34811344df69…` |
| [REPORT.md](REPORT.md) | Run scientific report | `92ef25c28d939eb4…` |
| [observations.csv](observations.csv) | Recorded observations | `affd07f2a262fbce…` |
| [selection.csv](selection.csv) | Selected candidates | `2f932dc3e0b3e281…` |
| [selection_seal.json](selection_seal.json) | Selection seal | `9dd7620db180837a…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage record | `a96cd3342998b421…` |
