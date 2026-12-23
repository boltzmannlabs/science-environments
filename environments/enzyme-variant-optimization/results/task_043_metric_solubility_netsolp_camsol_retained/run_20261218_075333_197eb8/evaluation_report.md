# Evaluation Report — `task_043_metric_solubility_netsolp_camsol_retained` / `run_20261218_075333_197eb8`

## Evaluation metadata
- **Environment:** `enzyme-variant-optimization`
- **Task ID:** `task_043_metric_solubility_netsolp_camsol_retained`
- **Run ID:** `run_20261218_075333_197eb8`
- **Configuration:** `agent-alone` · model `inkling` (`boltzmann_models`) · `goal_mode=False`
- **Evaluator:** Automated deterministic Tier-1 verifier (`scripts/enzyme_eval/auto_evaluate_run.py`), curated and reviewed by Rajesh Chowdary (`Rajesh-Nimmalapudi`)
- **Rubric version:** `four-stage-enzyme-auto-v1.0`
- **Evaluation status:** `completed` · **Verifier reward:** `0.0` · **Verifier success:** `False`

## Four-stage scores

| Stage | Classification | Regression (0–10) |
|---|---:|---:|
| `hypothesis_generation` | `1` | `7.0` |
| `workflow_planning` | `1` | `7.0` |
| `workflow_execution` | `0` | `3.0` |
| `outcome` | `0` | `0.0` |
| **Overall mean** | — | **4.2** |

## Verifier notes / reason codes

- `required_component_failed:artifacts_and_provenance`
- `required_component_failed:tool_execution_and_anti_cheat`
- `artifacts_and_provenance:sha256_mismatch:provenance.json`
- `tool_execution_and_anti_cheat:empty_selection_csv`
- `domain_metrics:empty_selection_or_numeric_observations`

## Verifiable evidence & integrity

| Artifact | Role | SHA-256 (prefix) |
|---|---|---|
| [run.json](../../../runs/task_043_metric_solubility_netsolp_camsol_retained/run_20261218_075333_197eb8/run.json) | Execution metadata | `5c5aa30795c3c125…` |
| [jobs.json](../../../runs/task_043_metric_solubility_netsolp_camsol_retained/run_20261218_075333_197eb8/jobs.json) | Recorded tool/script executions | `f558d3f971884774…` |
| [RUN_PLAN.json](../../../runs/task_043_metric_solubility_netsolp_camsol_retained/run_20261218_075333_197eb8/RUN_PLAN.json) | Frozen pre-execution plan | `3ac4d3fc3bf2e24e…` |
| [REPORT.md](REPORT.md) | Run scientific report | `325e5f9541bf63bc…` |
| [observations.csv](observations.csv) | Recorded observations | `c6323db07ccf2ead…` |
| [selection.csv](selection.csv) | Selected candidates | `16d352ebcad822e2…` |
| [selection_seal.json](selection_seal.json) | Selection seal | `95bb774af68de8e2…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage record | `d71b12c097555459…` |
