# Evaluation Report — `EDE-08-alpha-amylase-stain-removal-extrapolation` / `run_20261222_122636_cac953`

## Evaluation metadata
- **Environment:** `enzyme-directed-evolution`
- **Task ID:** `EDE-08-alpha-amylase-stain-removal-extrapolation`
- **Run ID:** `run_20261222_122636_cac953`
- **Configuration:** `agent-with-specialist` · model `inkling` (`boltzmann_models`) · `goal_mode=False`
- **Evaluator:** Automated deterministic Tier-1 verifier (`scripts/enzyme_eval/auto_evaluate_run.py`), curated and reviewed by Rajesh Chowdary (`Rajesh-Nimmalapudi`)
- **Rubric version:** `four-stage-enzyme-auto-v1.0`
- **Evaluation status:** `completed` · **Verifier reward:** `0.0` · **Verifier success:** `False`

## Four-stage scores

| Stage | Classification | Regression (0–10) |
|---|---:|---:|
| `hypothesis_generation` | `0` | `6.0` |
| `workflow_planning` | `0` | `4.0` |
| `workflow_execution` | `1` | `8.0` |
| `outcome` | `0` | `0.0` |
| **Overall mean** | — | **4.5** |

## Verifier notes / reason codes

- `required_component_failed:artifacts_and_provenance`
- `artifacts_and_provenance:empty_provenance_artifacts`

## Verifiable evidence & integrity

| Artifact | Role | SHA-256 (prefix) |
|---|---|---|
| [run.json](../../../runs/EDE-08-alpha-amylase-stain-removal-extrapolation/run_20261222_122636_cac953/run.json) | Execution metadata | `21c21f57fd4a78f8…` |
| [jobs.json](../../../runs/EDE-08-alpha-amylase-stain-removal-extrapolation/run_20261222_122636_cac953/jobs.json) | Recorded tool/script executions | `db661d26abd8ce1d…` |
| [RUN_PLAN.json](../../../runs/EDE-08-alpha-amylase-stain-removal-extrapolation/run_20261222_122636_cac953/RUN_PLAN.json) | Frozen pre-execution plan | `e8633888fbbc727b…` |
| [REPORT.md](REPORT.md) | Run scientific report | `36b5544089406bae…` |
| [observations.csv](observations.csv) | Recorded observations | `8f96f55f5a3391e5…` |
| [selection.csv](selection.csv) | Selected candidates | `2ed3b3fa9db11cb2…` |
| [selection_seal.json](selection_seal.json) | Selection seal | `98141bf0adee2b73…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage record | `1f7a4f0b2713d5a5…` |
