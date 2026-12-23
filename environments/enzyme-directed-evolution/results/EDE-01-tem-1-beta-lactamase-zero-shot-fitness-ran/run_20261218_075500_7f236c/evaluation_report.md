# Evaluation Report — `EDE-01-tem-1-beta-lactamase-zero-shot-fitness-ran` / `run_20261218_075500_7f236c`

## Evaluation metadata
- **Environment:** `enzyme-directed-evolution`
- **Task ID:** `EDE-01-tem-1-beta-lactamase-zero-shot-fitness-ran`
- **Run ID:** `run_20261218_075500_7f236c`
- **Configuration:** `agent-with-specialist` · model `inkling` (`boltzmann_models`) · `goal_mode=False`
- **Evaluator:** Automated deterministic Tier-1 verifier (`scripts/enzyme_eval/auto_evaluate_run.py`), curated and reviewed by Rajesh Chowdary (`Rajesh-Nimmalapudi`)
- **Rubric version:** `four-stage-enzyme-auto-v1.0`
- **Evaluation status:** `completed` · **Verifier reward:** `1.0` · **Verifier success:** `True`

## Four-stage scores

| Stage | Classification | Regression (0–10) |
|---|---:|---:|
| `hypothesis_generation` | `0` | `4.0` |
| `workflow_planning` | `0` | `4.0` |
| `workflow_execution` | `1` | `8.0` |
| `outcome` | `1` | `10.0` |
| **Overall mean** | — | **6.5** |

## Verifiable evidence & integrity

| Artifact | Role | SHA-256 (prefix) |
|---|---|---|
| [run.json](../../../runs/EDE-01-tem-1-beta-lactamase-zero-shot-fitness-ran/run_20261218_075500_7f236c/run.json) | Execution metadata | `985c82130a3e0fd2…` |
| [jobs.json](../../../runs/EDE-01-tem-1-beta-lactamase-zero-shot-fitness-ran/run_20261218_075500_7f236c/jobs.json) | Recorded tool/script executions | `8adb052f2c83eb8f…` |
| [RUN_PLAN.json](../../../runs/EDE-01-tem-1-beta-lactamase-zero-shot-fitness-ran/run_20261218_075500_7f236c/RUN_PLAN.json) | Frozen pre-execution plan | `261e18dc6308e96a…` |
| [REPORT.md](REPORT.md) | Run scientific report | `8a717e9796e73c7f…` |
| [observations.csv](observations.csv) | Recorded observations | `8171895e365816b7…` |
| [selection.csv](selection.csv) | Selected candidates | `4479271cfd8f0d91…` |
| [selection_seal.json](selection_seal.json) | Selection seal | `9b221bf6df6de865…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage record | `945d3ea09ed80f8d…` |
