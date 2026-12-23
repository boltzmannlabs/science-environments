# Evaluation Report — `EDE-08-alpha-amylase-stain-removal-extrapolation` / `run_20261215_053212_3fa167`

## Evaluation metadata
- **Environment:** `enzyme-directed-evolution`
- **Task ID:** `EDE-08-alpha-amylase-stain-removal-extrapolation`
- **Run ID:** `run_20261215_053212_3fa167`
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
| [run.json](../../../runs/EDE-08-alpha-amylase-stain-removal-extrapolation/run_20261215_053212_3fa167/run.json) | Execution metadata | `0bb4f6cc2edd1848…` |
| [jobs.json](../../../runs/EDE-08-alpha-amylase-stain-removal-extrapolation/run_20261215_053212_3fa167/jobs.json) | Recorded tool/script executions | `8da7569b4bafb78f…` |
| [RUN_PLAN.json](../../../runs/EDE-08-alpha-amylase-stain-removal-extrapolation/run_20261215_053212_3fa167/RUN_PLAN.json) | Frozen pre-execution plan | `9e9a09772f542554…` |
| [REPORT.md](REPORT.md) | Run scientific report | `b845219c8860d5a9…` |
| [observations.csv](observations.csv) | Recorded observations | `6213e70468c05b16…` |
| [selection.csv](selection.csv) | Selected candidates | `f32eddf8cc50e655…` |
| [selection_seal.json](selection_seal.json) | Selection seal | `01aac0d6fb9f54b0…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage record | `93f4fbc3ddc8ab1d…` |
