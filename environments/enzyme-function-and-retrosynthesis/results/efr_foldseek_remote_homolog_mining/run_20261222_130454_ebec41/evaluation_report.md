# Evaluation Report — `efr_foldseek_remote_homolog_mining` / `run_20261222_130454_ebec41`

## Evaluation metadata
- **Environment:** `enzyme-function-and-retrosynthesis`
- **Task ID:** `efr_foldseek_remote_homolog_mining`
- **Run ID:** `run_20261222_130454_ebec41`
- **Configuration:** `agent-alone` · model `inkling` (`boltzmann_models`) · `goal_mode=True`
- **Evaluator:** Automated deterministic Tier-1 verifier (`scripts/enzyme_eval/auto_evaluate_run.py`), curated and reviewed by Rajesh Chowdary (`Rajesh-Nimmalapudi`)
- **Rubric version:** `four-stage-enzyme-auto-v1.0`
- **Evaluation status:** `completed` · **Verifier reward:** `0.0` · **Verifier success:** `False`

## Four-stage scores

| Stage | Classification | Regression (0–10) |
|---|---:|---:|
| `hypothesis_generation` | `0` | `4.0` |
| `workflow_planning` | `0` | `4.0` |
| `workflow_execution` | `0` | `0.0` |
| `outcome` | `0` | `0.0` |
| **Overall mean** | — | **2.0** |

## Verifier notes / reason codes

- `required_component_failed:artifacts_and_provenance`
- `required_component_failed:tool_execution_and_anti_cheat`
- `artifacts_and_provenance:empty_provenance_artifacts`
- `tool_execution_and_anti_cheat:no_verified_completed_jobs`

## Verifiable evidence & integrity

| Artifact | Role | SHA-256 (prefix) |
|---|---|---|
| [run.json](../../../runs/efr_foldseek_remote_homolog_mining/run_20261222_130454_ebec41/run.json) | Execution metadata | `b46ee47d0e6be49e…` |
| [jobs.json](../../../runs/efr_foldseek_remote_homolog_mining/run_20261222_130454_ebec41/jobs.json) | Recorded tool/script executions | `29f6db382c39a5d6…` |
| [RUN_PLAN.json](../../../runs/efr_foldseek_remote_homolog_mining/run_20261222_130454_ebec41/RUN_PLAN.json) | Frozen pre-execution plan | `db8a668a2f0e26a4…` |
| [REPORT.md](REPORT.md) | Run scientific report | `246a65c803d58743…` |
| [observations.csv](observations.csv) | Recorded observations | `9d8947dcdbf75529…` |
| [selection.csv](selection.csv) | Selected candidates | `61a93a1704537123…` |
| [selection_seal.json](selection_seal.json) | Selection seal | `bea7e2e6c80c97a5…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage record | `d0f9ee40df4028e3…` |
