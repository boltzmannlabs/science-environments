# Evaluation Report — `TASK-014` / `run_20261222_130454_ebec41`

## Evaluation metadata
- **Environment:** `enzyme-function-and-retrosynthesis`
- **Task ID:** `TASK-014` ([task.md](../../../tasks/TASK-014-twilight-zone-remote-homolog-mining/task.md))
- **Run ID:** `run_20261222_130454_ebec41`
- **Configuration:** `agent-alone` · model `inkling` (`boltzmann_models`) · `goal_mode=True`
- **Evaluator:** Automated deterministic Tier-1 verifier (`scripts/enzyme_eval/auto_evaluate_run.py`), reviewed by Rajesh Chowdary (`Rajesh-Nimmalapudi`)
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
| [run.json](../../../runs/TASK-014/run_20261222_130454_ebec41/run.json) | Execution metadata | `db97cd650c924100…` |
| [jobs.json](../../../runs/TASK-014/run_20261222_130454_ebec41/jobs.json) | Recorded tool/script executions | `29f6db382c39a5d6…` |
| [RUN_PLAN.json](../../../runs/TASK-014/run_20261222_130454_ebec41/RUN_PLAN.json) | Frozen pre-execution plan | `db8a668a2f0e26a4…` |
| [REPORT.md](REPORT.md) | Run scientific report | `246a65c803d58743…` |
| [selection_seal.json](selection_seal.json) | Selection seal | `bea7e2e6c80c97a5…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage record | `06e4c5ec95946a28…` |
| [observations.csv](artifacts/sha256-9d8947dcdbf75529-3e5f7135_agent-scientist_20261222T130454Z_ebec41_inkling_unreported.csv) | Normalized scientific artifact (`sha256-9d8947dcdbf75529-3e5f7135_agent-scientist_20261222T130454Z_ebec41_inkling_unreported.csv`) | `9d8947dcdbf75529…` |
| [selection.csv](artifacts/sha256-61a93a1704537123-bc803f2a_agent-scientist_20261222T130454Z_ebec41_inkling_unreported.csv) | Normalized scientific artifact (`sha256-61a93a1704537123-bc803f2a_agent-scientist_20261222T130454Z_ebec41_inkling_unreported.csv`) | `61a93a1704537123…` |
