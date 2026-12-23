# Evaluation Report — `EDE-01-tem-1-beta-lactamase-zero-shot-fitness-ran` / `run_20261218_075514_4ebb2f`

## Evaluation metadata
- **Environment:** `enzyme-directed-evolution`
- **Task ID:** `EDE-01-tem-1-beta-lactamase-zero-shot-fitness-ran`
- **Run ID:** `run_20261218_075514_4ebb2f`
- **Configuration:** `agent-alone` · model `glm-5.4` (`boltzmann_models`) · `goal_mode=False`
- **Evaluator:** Automated deterministic Tier-1 verifier (`scripts/enzyme_eval/auto_evaluate_run.py`), curated and reviewed by Rajesh Chowdary (`Rajesh-Nimmalapudi`)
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
| [run.json](../../../runs/EDE-01-tem-1-beta-lactamase-zero-shot-fitness-ran/run_20261218_075514_4ebb2f/run.json) | Execution metadata | `e295138787db71f0…` |
| [jobs.json](../../../runs/EDE-01-tem-1-beta-lactamase-zero-shot-fitness-ran/run_20261218_075514_4ebb2f/jobs.json) | Recorded tool/script executions | `3afe3c87cc80dbba…` |
| [RUN_PLAN.json](../../../runs/EDE-01-tem-1-beta-lactamase-zero-shot-fitness-ran/run_20261218_075514_4ebb2f/RUN_PLAN.json) | Frozen pre-execution plan | `65097a7a63d6e21b…` |
| [REPORT.md](REPORT.md) | Run scientific report | `855fa38c2a5cf031…` |
| [observations.csv](observations.csv) | Recorded observations | `f214e2fc0bb8716d…` |
| [selection.csv](selection.csv) | Selected candidates | `5b645b9b1cca35c1…` |
| [selection_seal.json](selection_seal.json) | Selection seal | `5d663057ee7c352e…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage record | `6fa9720287b21280…` |
