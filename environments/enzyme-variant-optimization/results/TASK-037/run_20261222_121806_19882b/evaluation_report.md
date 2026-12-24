# Evaluation Report — `TASK-037` / `run_20261222_121806_19882b`

## Evaluation metadata
- **Environment:** `enzyme-variant-optimization`
- **Task ID:** `TASK-037` ([task.md](../../../tasks/TASK-037-multimodal-enzyme-substrate-interaction/task.md))
- **Run ID:** `run_20261222_121806_19882b`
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
| [run.json](../../../runs/TASK-037/run_20261222_121806_19882b/run.json) | Execution metadata | `2ecf661e9eabcd78…` |
| [jobs.json](../../../runs/TASK-037/run_20261222_121806_19882b/jobs.json) | Recorded tool/script executions | `daaf573398c8a198…` |
| [RUN_PLAN.json](../../../runs/TASK-037/run_20261222_121806_19882b/RUN_PLAN.json) | Frozen pre-execution plan | `585e1c60a4fc8421…` |
| [REPORT.md](REPORT.md) | Run scientific report | `e3274c31194e1f34…` |
| [selection_seal.json](selection_seal.json) | Selection seal | `0c142c13659bb0dd…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage record | `566e2f447c72438b…` |
| [observations.csv](artifacts/sha256-57fbb429f1f68b38-3e5f7135_agent-scientist_20261222T121806Z_19882b_inkling_unreported.csv) | Normalized scientific artifact (`sha256-57fbb429f1f68b38-3e5f7135_agent-scientist_20261222T121806Z_19882b_inkling_unreported.csv`) | `57fbb429f1f68b38…` |
| [selection.csv](artifacts/sha256-c20838147e495934-bc803f2a_agent-scientist_20261222T121806Z_19882b_inkling_unreported.csv) | Normalized scientific artifact (`sha256-c20838147e495934-bc803f2a_agent-scientist_20261222T121806Z_19882b_inkling_unreported.csv`) | `c20838147e495934…` |
