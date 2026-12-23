# Evaluation Report — `EDE-01-tem-1-beta-lactamase-zero-shot-fitness-ran` / `run_20261222_122656_d9e201`

## Evaluation metadata
- **Environment:** `enzyme-directed-evolution`
- **Task ID:** `EDE-01-tem-1-beta-lactamase-zero-shot-fitness-ran`
- **Run ID:** `run_20261222_122656_d9e201`
- **Configuration:** `agent-alone` · model `qwen4-35b` (`boltzmann_models`) · `goal_mode=False`
- **Evaluator:** Automated deterministic Tier-1 verifier (`scripts/enzyme_eval/auto_evaluate_run.py`), curated and reviewed by Rajesh Chowdary (`Rajesh-Nimmalapudi`)
- **Rubric version:** `four-stage-enzyme-auto-v1.0`
- **Evaluation status:** `completed` · **Verifier reward:** `1.0` · **Verifier success:** `True`

## Four-stage scores

| Stage | Classification | Regression (0–10) |
|---|---:|---:|
| `hypothesis_generation` | `0` | `4.0` |
| `workflow_planning` | `1` | `7.0` |
| `workflow_execution` | `1` | `8.0` |
| `outcome` | `1` | `10.0` |
| **Overall mean** | — | **7.2** |

## Verifiable evidence & integrity

| Artifact | Role | SHA-256 (prefix) |
|---|---|---|
| [run.json](../../../runs/EDE-01-tem-1-beta-lactamase-zero-shot-fitness-ran/run_20261222_122656_d9e201/run.json) | Execution metadata | `de00724a05130f12…` |
| [jobs.json](../../../runs/EDE-01-tem-1-beta-lactamase-zero-shot-fitness-ran/run_20261222_122656_d9e201/jobs.json) | Recorded tool/script executions | `ed6e4b81e4ac2890…` |
| [RUN_PLAN.json](../../../runs/EDE-01-tem-1-beta-lactamase-zero-shot-fitness-ran/run_20261222_122656_d9e201/RUN_PLAN.json) | Frozen pre-execution plan | `628c7793ecd7e33d…` |
| [REPORT.md](REPORT.md) | Run scientific report | `65f5c2de19d14822…` |
| [observations.csv](observations.csv) | Recorded observations | `f309342b842c7d4a…` |
| [selection.csv](selection.csv) | Selected candidates | `609b2603522d6c20…` |
| [selection_seal.json](selection_seal.json) | Selection seal | `8d9eb562a2166aa2…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage record | `e51a6981f64d374d…` |
