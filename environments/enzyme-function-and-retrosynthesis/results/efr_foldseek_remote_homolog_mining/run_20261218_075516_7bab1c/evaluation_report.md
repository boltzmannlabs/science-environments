# Evaluation Report — `efr_foldseek_remote_homolog_mining` / `run_20261218_075516_7bab1c`

## Evaluation metadata
- **Environment:** `enzyme-function-and-retrosynthesis`
- **Task ID:** `efr_foldseek_remote_homolog_mining`
- **Run ID:** `run_20261218_075516_7bab1c`
- **Configuration:** `agent-alone` · model `glm-5.4` (`boltzmann_models`) · `goal_mode=False`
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
- `artifacts_and_provenance:sha256_mismatch:REPORT.md`
- `tool_execution_and_anti_cheat:no_verified_completed_jobs`

## Verifiable evidence & integrity

| Artifact | Role | SHA-256 (prefix) |
|---|---|---|
| [run.json](../../../runs/efr_foldseek_remote_homolog_mining/run_20261218_075516_7bab1c/run.json) | Execution metadata | `0bb7801dd56ace80…` |
| [jobs.json](../../../runs/efr_foldseek_remote_homolog_mining/run_20261218_075516_7bab1c/jobs.json) | Recorded tool/script executions | `28073a8660dee99e…` |
| [RUN_PLAN.json](../../../runs/efr_foldseek_remote_homolog_mining/run_20261218_075516_7bab1c/RUN_PLAN.json) | Frozen pre-execution plan | `e856754bd05ceecc…` |
| [REPORT.md](REPORT.md) | Run scientific report | `06355e06a2f5bd2b…` |
| [observations.csv](observations.csv) | Recorded observations | `5ba555596c9a9ab1…` |
| [selection.csv](selection.csv) | Selected candidates | `a00861c8b51892be…` |
| [selection_seal.json](selection_seal.json) | Selection seal | `4f4531a24b77f68c…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage record | `e7e98fdc4cbb120b…` |
