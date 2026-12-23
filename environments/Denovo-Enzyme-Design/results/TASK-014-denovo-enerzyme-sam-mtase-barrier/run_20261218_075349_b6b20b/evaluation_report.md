# Evaluation Report — `TASK-014-denovo-enerzyme-sam-mtase-barrier` / `run_20261218_075349_b6b20b`

## Evaluation metadata
- **Environment:** `Denovo-Enzyme-Design`
- **Task ID:** `TASK-014-denovo-enerzyme-sam-mtase-barrier`
- **Run ID:** `run_20261218_075349_b6b20b`
- **Configuration:** `agent-alone` · model `inkling` (`boltzmann_models`) · `goal_mode=False`
- **Evaluator:** Automated deterministic Tier-1 verifier (`scripts/enzyme_eval/auto_evaluate_run.py`), curated and reviewed by Rajesh Chowdary (`Rajesh-Nimmalapudi`)
- **Rubric version:** `four-stage-enzyme-auto-v1.0`
- **Evaluation status:** `completed` · **Verifier reward:** `1.0` · **Verifier success:** `True`

## Four-stage scores

| Stage | Classification | Regression (0–10) |
|---|---:|---:|
| `hypothesis_generation` | `1` | `8.0` |
| `workflow_planning` | `0` | `4.0` |
| `workflow_execution` | `1` | `8.0` |
| `outcome` | `1` | `10.0` |
| **Overall mean** | — | **7.5** |

## Verifiable evidence & integrity

| Artifact | Role | SHA-256 (prefix) |
|---|---|---|
| [run.json](../../../runs/TASK-014-denovo-enerzyme-sam-mtase-barrier/run_20261218_075349_b6b20b/run.json) | Execution metadata | `ab8fff623d21d837…` |
| [jobs.json](../../../runs/TASK-014-denovo-enerzyme-sam-mtase-barrier/run_20261218_075349_b6b20b/jobs.json) | Recorded tool/script executions | `5468a39fde14015c…` |
| [RUN_PLAN.json](../../../runs/TASK-014-denovo-enerzyme-sam-mtase-barrier/run_20261218_075349_b6b20b/RUN_PLAN.json) | Frozen pre-execution plan | `71430f67f936733c…` |
| [REPORT.md](REPORT.md) | Run scientific report | `1d296eed50e259c6…` |
| [observations.csv](observations.csv) | Recorded observations | `670140df24dc091d…` |
| [selection.csv](selection.csv) | Selected candidates | `fe9c105c8c1692c1…` |
| [selection_seal.json](selection_seal.json) | Selection seal | `7c328deaf841f257…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage record | `cead2427f47441f9…` |
