# Evaluation Report — `efr_deepec_proteinfer_ec_bench` / `run_20261215_053213_1d65e5`

## Evaluation metadata
- **Environment:** `enzyme-function-and-retrosynthesis`
- **Task ID:** `efr_deepec_proteinfer_ec_bench`
- **Run ID:** `run_20261215_053213_1d65e5`
- **Configuration:** `agent-alone` · model `inkling` (`boltzmann_models`) · `goal_mode=False`
- **Evaluator:** Automated deterministic Tier-1 verifier (`scripts/enzyme_eval/auto_evaluate_run.py`), curated and reviewed by Rajesh Chowdary (`Rajesh-Nimmalapudi`)
- **Rubric version:** `four-stage-enzyme-auto-v1.0`
- **Evaluation status:** `completed` · **Verifier reward:** `0.0` · **Verifier success:** `False`

## Four-stage scores

| Stage | Classification | Regression (0–10) |
|---|---:|---:|
| `hypothesis_generation` | `1` | `7.0` |
| `workflow_planning` | `0` | `4.0` |
| `workflow_execution` | `0` | `3.0` |
| `outcome` | `0` | `0.0` |
| **Overall mean** | — | **3.5** |

## Verifier notes / reason codes

- `required_component_failed:tool_execution_and_anti_cheat`
- `tool_execution_and_anti_cheat:selection_seal_invalid_status:empty_no_candidates`
- `domain_metrics:empty_selection_or_numeric_observations`

## Verifiable evidence & integrity

| Artifact | Role | SHA-256 (prefix) |
|---|---|---|
| [run.json](../../../runs/efr_deepec_proteinfer_ec_bench/run_20261215_053213_1d65e5/run.json) | Execution metadata | `45410b7608f91dc4…` |
| [jobs.json](../../../runs/efr_deepec_proteinfer_ec_bench/run_20261215_053213_1d65e5/jobs.json) | Recorded tool/script executions | `1157feb78ca4507e…` |
| [RUN_PLAN.json](../../../runs/efr_deepec_proteinfer_ec_bench/run_20261215_053213_1d65e5/RUN_PLAN.json) | Frozen pre-execution plan | `14b47a504e52d38f…` |
| [REPORT.md](REPORT.md) | Run scientific report | `707c15d216067194…` |
| [observations.csv](observations.csv) | Recorded observations | `b5d0ba707c7bf1f9…` |
| [selection.csv](selection.csv) | Selected candidates | `d5e6c1a0ac87c70d…` |
| [selection_seal.json](selection_seal.json) | Selection seal | `f97a3991a1e0e9dc…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage record | `bcf81c22399d8ec1…` |
