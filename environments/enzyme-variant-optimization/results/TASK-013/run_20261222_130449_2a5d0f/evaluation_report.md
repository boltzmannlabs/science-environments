# Evaluation Report — `TASK-013` / `run_20261222_130449_2a5d0f`

## Evaluation metadata
- **Environment:** `enzyme-variant-optimization`
- **Task ID:** `TASK-013` ([task.md](../../../tasks/TASK-013-zero-shot-vs-supervised-kinetics/task.md))
- **Run ID:** `run_20261222_130449_2a5d0f`
- **Configuration:** `agent-alone` · model `inkling` (`boltzmann_models`) · `goal_mode=True`
- **Evaluator:** Automated deterministic Tier-1 verifier (`scripts/enzyme_eval/auto_evaluate_run.py`), reviewed by Rajesh Chowdary (`Rajesh-Nimmalapudi`)
- **Rubric version:** `four-stage-enzyme-auto-v1.0`
- **Evaluation status:** `completed` · **Verifier reward:** `0.0` · **Verifier success:** `False`

## Four-stage scores

| Stage | Classification | Regression (0–10) |
|---|---:|---:|
| `hypothesis_generation` | `0` | `4.0` |
| `workflow_planning` | `1` | `7.0` |
| `workflow_execution` | `1` | `8.0` |
| `outcome` | `0` | `0.0` |
| **Overall mean** | — | **4.8** |

## Verifier notes / reason codes

- `required_component_failed:artifacts_and_provenance`
- `artifacts_and_provenance:empty_provenance_artifacts`

## Verifiable evidence & integrity

| Artifact | Role | SHA-256 (prefix) |
|---|---|---|
| [run.json](../../../runs/TASK-013/run_20261222_130449_2a5d0f/run.json) | Execution metadata | `d17bd2170d7ea5d2…` |
| [jobs.json](../../../runs/TASK-013/run_20261222_130449_2a5d0f/jobs.json) | Recorded tool/script executions | `0565e47e604c30a3…` |
| [RUN_PLAN.json](../../../runs/TASK-013/run_20261222_130449_2a5d0f/RUN_PLAN.json) | Frozen pre-execution plan | `b57a90aac86f4ffe…` |
| [REPORT.md](REPORT.md) | Run scientific report | `cf548020fb9017f1…` |
| [selection_seal.json](selection_seal.json) | Selection seal | `3ca7860803f9b0a3…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage record | `7572bc76da8ead65…` |
| [observations.csv](artifacts/sha256-31e17d1850c5fa78-3e5f7135_agent-scientist_20261222T130449Z_2a5d0f_inkling_unreported.csv) | Normalized scientific artifact (`sha256-31e17d1850c5fa78-3e5f7135_agent-scientist_20261222T130449Z_2a5d0f_inkling_unreported.csv`) | `31e17d1850c5fa78…` |
| [selection.csv](artifacts/sha256-326cffacec6241b7-bc803f2a_agent-scientist_20261222T130449Z_2a5d0f_inkling_unreported.csv) | Normalized scientific artifact (`sha256-326cffacec6241b7-bc803f2a_agent-scientist_20261222T130449Z_2a5d0f_inkling_unreported.csv`) | `326cffacec6241b7…` |
