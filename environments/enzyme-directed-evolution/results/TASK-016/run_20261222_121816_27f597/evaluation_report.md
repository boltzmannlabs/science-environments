# Evaluation Report — `TASK-016` / `run_20261222_121816_27f597`

## Evaluation metadata
- **Environment:** `enzyme-directed-evolution`
- **Task ID:** `TASK-016` ([task.md](../../../tasks/TASK-016-petase-activity-thermostability-ranking/task.md))
- **Run ID:** `run_20261222_121816_27f597`
- **Configuration:** `agent-alone` · model `inkling` (`boltzmann_models`) · `goal_mode=False`
- **Evaluator:** Automated deterministic Tier-1 verifier (`scripts/enzyme_eval/auto_evaluate_run.py`), reviewed by Rajesh Chowdary (`Rajesh-Nimmalapudi`)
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
| [run.json](../../../runs/TASK-016/run_20261222_121816_27f597/run.json) | Execution metadata | `75a7d9064ad0e5b5…` |
| [jobs.json](../../../runs/TASK-016/run_20261222_121816_27f597/jobs.json) | Recorded tool/script executions | `768a231084ee3391…` |
| [RUN_PLAN.json](../../../runs/TASK-016/run_20261222_121816_27f597/RUN_PLAN.json) | Frozen pre-execution plan | `be0597fb9938f6f8…` |
| [REPORT.md](REPORT.md) | Run scientific report | `71f93d8575cf4ec6…` |
| [selection_seal.json](selection_seal.json) | Selection seal | `b3dba84b7f6c9cd4…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage record | `8f44a29970f1500b…` |
| [observations.csv](artifacts/sha256-91ff397e458bb52c-3e5f7135_agent-scientist_20261222T121816Z_27f597_inkling_unreported.csv) | Normalized scientific artifact (`sha256-91ff397e458bb52c-3e5f7135_agent-scientist_20261222T121816Z_27f597_inkling_unreported.csv`) | `91ff397e458bb52c…` |
| [selection.csv](artifacts/sha256-0241e8af78679b8e-bc803f2a_agent-scientist_20261222T121816Z_27f597_inkling_unreported.csv) | Normalized scientific artifact (`sha256-0241e8af78679b8e-bc803f2a_agent-scientist_20261222T121816Z_27f597_inkling_unreported.csv`) | `0241e8af78679b8e…` |
