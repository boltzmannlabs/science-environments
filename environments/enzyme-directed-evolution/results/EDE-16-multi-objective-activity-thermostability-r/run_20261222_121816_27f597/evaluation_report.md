# Evaluation Report — `EDE-16-multi-objective-activity-thermostability-r` / `run_20261222_121816_27f597`

## Evaluation metadata
- **Environment:** `enzyme-directed-evolution`
- **Task ID:** `EDE-16-multi-objective-activity-thermostability-r`
- **Run ID:** `run_20261222_121816_27f597`
- **Configuration:** `agent-alone` · model `inkling` (`boltzmann_models`) · `goal_mode=False`
- **Evaluator:** Automated deterministic Tier-1 verifier (`scripts/enzyme_eval/auto_evaluate_run.py`), curated and reviewed by Rajesh Chowdary (`Rajesh-Nimmalapudi`)
- **Rubric version:** `four-stage-enzyme-auto-v1.0`
- **Evaluation status:** `completed` · **Verifier reward:** `0.0` · **Verifier success:** `False`

## Four-stage scores

| Stage | Classification | Regression (0–10) |
|---|---:|---:|
| `hypothesis_generation` | `0` | `4.0` |
| `workflow_planning` | `0` | `4.0` |
| `workflow_execution` | `1` | `8.0` |
| `outcome` | `0` | `0.0` |
| **Overall mean** | — | **4.0** |

## Verifier notes / reason codes

- `required_component_failed:artifacts_and_provenance`
- `artifacts_and_provenance:empty_provenance_artifacts`

## Verifiable evidence & integrity

| Artifact | Role | SHA-256 (prefix) |
|---|---|---|
| [run.json](../../../runs/EDE-16-multi-objective-activity-thermostability-r/run_20261222_121816_27f597/run.json) | Execution metadata | `4b9459be811c08db…` |
| [jobs.json](../../../runs/EDE-16-multi-objective-activity-thermostability-r/run_20261222_121816_27f597/jobs.json) | Recorded tool/script executions | `768a231084ee3391…` |
| [RUN_PLAN.json](../../../runs/EDE-16-multi-objective-activity-thermostability-r/run_20261222_121816_27f597/RUN_PLAN.json) | Frozen pre-execution plan | `be0597fb9938f6f8…` |
| [REPORT.md](REPORT.md) | Run scientific report | `71f93d8575cf4ec6…` |
| [observations.csv](observations.csv) | Recorded observations | `91ff397e458bb52c…` |
| [selection.csv](selection.csv) | Selected candidates | `0241e8af78679b8e…` |
| [selection_seal.json](selection_seal.json) | Selection seal | `b3dba84b7f6c9cd4…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage record | `2628f3d8a5c1571f…` |
