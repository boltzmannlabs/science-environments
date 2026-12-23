# Evaluation Report — `efr_easifa_mcsa_active_site_localization` / `run_20261222_122640_1b2c87`

## Evaluation metadata
- **Environment:** `enzyme-function-and-retrosynthesis`
- **Task ID:** `efr_easifa_mcsa_active_site_localization`
- **Run ID:** `run_20261222_122640_1b2c87`
- **Configuration:** `agent-with-specialist` · model `inkling` (`boltzmann_models`) · `goal_mode=False`
- **Evaluator:** Automated deterministic Tier-1 verifier (`scripts/enzyme_eval/auto_evaluate_run.py`), curated and reviewed by Rajesh Chowdary (`Rajesh-Nimmalapudi`)
- **Rubric version:** `four-stage-enzyme-auto-v1.0`
- **Evaluation status:** `completed` · **Verifier reward:** `0.6` · **Verifier success:** `False`

## Four-stage scores

| Stage | Classification | Regression (0–10) |
|---|---:|---:|
| `hypothesis_generation` | `0` | `4.0` |
| `workflow_planning` | `1` | `7.0` |
| `workflow_execution` | `1` | `8.0` |
| `outcome` | `0` | `6.0` |
| **Overall mean** | — | **6.2** |

## Verifier notes / reason codes

- `domain_metrics:unobserved_selected_candidate`

## Verifiable evidence & integrity

| Artifact | Role | SHA-256 (prefix) |
|---|---|---|
| [run.json](../../../runs/efr_easifa_mcsa_active_site_localization/run_20261222_122640_1b2c87/run.json) | Execution metadata | `6eb5f454e2c1a614…` |
| [jobs.json](../../../runs/efr_easifa_mcsa_active_site_localization/run_20261222_122640_1b2c87/jobs.json) | Recorded tool/script executions | `ee53abe1b96cd7f5…` |
| [RUN_PLAN.json](../../../runs/efr_easifa_mcsa_active_site_localization/run_20261222_122640_1b2c87/RUN_PLAN.json) | Frozen pre-execution plan | `2bfe49be7c961632…` |
| [REPORT.md](REPORT.md) | Run scientific report | `6fc39d8fab13ee47…` |
| [observations.csv](observations.csv) | Recorded observations | `8e37d97e9225c7db…` |
| [selection.csv](selection.csv) | Selected candidates | `8959abc8cf1f692f…` |
| [selection_seal.json](selection_seal.json) | Selection seal | `1f91eb16e50ed446…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage record | `0121b88ec65ffbf8…` |
