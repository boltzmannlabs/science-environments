# Evaluation Report — `TASK-014` / `run_20261218_075516_7bab1c`

## Evaluation metadata
- **Environment:** `enzyme-function-and-retrosynthesis`
- **Task ID:** `TASK-014` ([task.md](../../../tasks/TASK-014-twilight-zone-remote-homolog-mining/task.md))
- **Run ID:** `run_20261218_075516_7bab1c`
- **Configuration:** `agent-alone` · model `glm-5.4` (`boltzmann_models`) · `goal_mode=False`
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
- `artifacts_and_provenance:sha256_mismatch:REPORT.md`
- `tool_execution_and_anti_cheat:no_verified_completed_jobs`

## Verifiable evidence & integrity

| Artifact | Role | SHA-256 (prefix) |
|---|---|---|
| [run.json](../../../runs/TASK-014/run_20261218_075516_7bab1c/run.json) | Execution metadata | `79c7aa17df9056fe…` |
| [jobs.json](../../../runs/TASK-014/run_20261218_075516_7bab1c/jobs.json) | Recorded tool/script executions | `28073a8660dee99e…` |
| [RUN_PLAN.json](../../../runs/TASK-014/run_20261218_075516_7bab1c/RUN_PLAN.json) | Frozen pre-execution plan | `e856754bd05ceecc…` |
| [REPORT.md](REPORT.md) | Run scientific report | `06355e06a2f5bd2b…` |
| [selection_seal.json](selection_seal.json) | Selection seal | `4f4531a24b77f68c…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage record | `40d5b5b22b46c804…` |
| [observations.csv](artifacts/sha256-5ba555596c9a9ab1-3e5f7135_agent-scientist_20261218T075516Z_7bab1c_glm-5.4_unreported.csv) | Normalized scientific artifact (`sha256-5ba555596c9a9ab1-3e5f7135_agent-scientist_20261218T075516Z_7bab1c_glm-5.4_unreported.csv`) | `5ba555596c9a9ab1…` |
| [selection.csv](artifacts/sha256-a00861c8b51892be-bc803f2a_agent-scientist_20261218T075516Z_7bab1c_glm-5.4_unreported.csv) | Normalized scientific artifact (`sha256-a00861c8b51892be-bc803f2a_agent-scientist_20261218T075516Z_7bab1c_glm-5.4_unreported.csv`) | `a00861c8b51892be…` |
