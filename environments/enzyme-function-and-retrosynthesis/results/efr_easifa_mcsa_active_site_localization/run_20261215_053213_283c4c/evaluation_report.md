# Evaluation Report — `efr_easifa_mcsa_active_site_localization` / `run_20261215_053213_283c4c`

## Evaluation metadata
- **Environment:** `enzyme-function-and-retrosynthesis`
- **Task ID:** `efr_easifa_mcsa_active_site_localization`
- **Run ID:** `run_20261215_053213_283c4c`
- **Configuration:** `agent-alone` · model `inkling` (`boltzmann_models`) · `goal_mode=False`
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
| [run.json](../../../runs/efr_easifa_mcsa_active_site_localization/run_20261215_053213_283c4c/run.json) | Execution metadata | `862e61eb353ef931…` |
| [jobs.json](../../../runs/efr_easifa_mcsa_active_site_localization/run_20261215_053213_283c4c/jobs.json) | Recorded tool/script executions | `eba7cbbc52b970e0…` |
| [RUN_PLAN.json](../../../runs/efr_easifa_mcsa_active_site_localization/run_20261215_053213_283c4c/RUN_PLAN.json) | Frozen pre-execution plan | `a4564221695522dd…` |
| [REPORT.md](REPORT.md) | Run scientific report | `eb19a9b04b48f53b…` |
| [observations.csv](observations.csv) | Recorded observations | `94bc0f1eac0775bc…` |
| [selection.csv](selection.csv) | Selected candidates | `60d02d433f9072f1…` |
| [selection_seal.json](selection_seal.json) | Selection seal | `e5b5224bf061552e…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage record | `cdf01218c6c8246c…` |
