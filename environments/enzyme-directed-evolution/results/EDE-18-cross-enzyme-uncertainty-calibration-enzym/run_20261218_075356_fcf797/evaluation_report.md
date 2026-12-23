# Evaluation Report — `EDE-18-cross-enzyme-uncertainty-calibration-enzym` / `run_20261218_075356_fcf797`

## Evaluation metadata
- **Environment:** `enzyme-directed-evolution`
- **Task ID:** `EDE-18-cross-enzyme-uncertainty-calibration-enzym`
- **Run ID:** `run_20261218_075356_fcf797`
- **Configuration:** `agent-alone` · model `inkling` (`boltzmann_models`) · `goal_mode=False`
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
| [run.json](../../../runs/EDE-18-cross-enzyme-uncertainty-calibration-enzym/run_20261218_075356_fcf797/run.json) | Execution metadata | `0a3a8fdc4cff0238…` |
| [jobs.json](../../../runs/EDE-18-cross-enzyme-uncertainty-calibration-enzym/run_20261218_075356_fcf797/jobs.json) | Recorded tool/script executions | `314ffd8c24308ed8…` |
| [RUN_PLAN.json](../../../runs/EDE-18-cross-enzyme-uncertainty-calibration-enzym/run_20261218_075356_fcf797/RUN_PLAN.json) | Frozen pre-execution plan | `c2ba9160e06d1832…` |
| [REPORT.md](REPORT.md) | Run scientific report | `59b963d3323d1068…` |
| [observations.csv](observations.csv) | Recorded observations | `5bde0cc322fe23c3…` |
| [selection.csv](selection.csv) | Selected candidates | `a623c4997f448f3b…` |
| [selection_seal.json](selection_seal.json) | Selection seal | `f2f87bb2b5694cf6…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage record | `2cce98feee872964…` |
