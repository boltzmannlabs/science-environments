# Evaluation Report — `TASK-011-denovo-placer-ensemble-preorganization` / `run_20261222_130451_3a9bb4`

## Evaluation metadata
- **Environment:** `Denovo-Enzyme-Design`
- **Task ID:** `TASK-011-denovo-placer-ensemble-preorganization`
- **Run ID:** `run_20261222_130451_3a9bb4`
- **Configuration:** `agent-alone` · model `inkling` (`boltzmann_models`) · `goal_mode=True`
- **Evaluator:** Automated deterministic Tier-1 verifier (`scripts/enzyme_eval/auto_evaluate_run.py`), curated and reviewed by Rajesh Chowdary (`Rajesh-Nimmalapudi`)
- **Rubric version:** `four-stage-enzyme-auto-v1.0`
- **Evaluation status:** `completed` · **Verifier reward:** `1.0` · **Verifier success:** `True`

## Four-stage scores

| Stage | Classification | Regression (0–10) |
|---|---:|---:|
| `hypothesis_generation` | `0` | `5.0` |
| `workflow_planning` | `0` | `4.0` |
| `workflow_execution` | `1` | `8.0` |
| `outcome` | `1` | `10.0` |
| **Overall mean** | — | **6.8** |

## Verifiable evidence & integrity

| Artifact | Role | SHA-256 (prefix) |
|---|---|---|
| [run.json](../../../runs/TASK-011-denovo-placer-ensemble-preorganization/run_20261222_130451_3a9bb4/run.json) | Execution metadata | `dd517c37f1ae3098…` |
| [jobs.json](../../../runs/TASK-011-denovo-placer-ensemble-preorganization/run_20261222_130451_3a9bb4/jobs.json) | Recorded tool/script executions | `5a860e7334efc7ae…` |
| [RUN_PLAN.json](../../../runs/TASK-011-denovo-placer-ensemble-preorganization/run_20261222_130451_3a9bb4/RUN_PLAN.json) | Frozen pre-execution plan | `125197b6c56b8c7c…` |
| [REPORT.md](REPORT.md) | Run scientific report | `559a93c41c337fad…` |
| [observations.csv](observations.csv) | Recorded observations | `7bbc14dda0cacdde…` |
| [selection.csv](selection.csv) | Selected candidates | `e4d8d33d932b41f8…` |
| [selection_seal.json](selection_seal.json) | Selection seal | `341087a64e4875d3…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage record | `eab5f984f5e65999…` |
