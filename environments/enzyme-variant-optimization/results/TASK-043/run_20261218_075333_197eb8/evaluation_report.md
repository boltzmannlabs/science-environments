# Evaluation Report — `TASK-043` / `run_20261218_075333_197eb8`

## Evaluation metadata
- **Environment:** `enzyme-variant-optimization`
- **Task ID:** `TASK-043` ([task.md](../../../tasks/TASK-043-solubility-retained-catalytic-activity/task.md))
- **Run ID:** `run_20261218_075333_197eb8`
- **Configuration:** `agent-alone` · model `inkling` (`boltzmann_models`) · `goal_mode=False`
- **Evaluator:** Automated deterministic Tier-1 verifier (`scripts/enzyme_eval/auto_evaluate_run.py`), reviewed by Rajesh Chowdary (`Rajesh-Nimmalapudi`)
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
| [run.json](../../../runs/TASK-043/run_20261218_075333_197eb8/run.json) | Execution metadata | `aa457c6298464783…` |
| [jobs.json](../../../runs/TASK-043/run_20261218_075333_197eb8/jobs.json) | Recorded tool/script executions | `f558d3f971884774…` |
| [RUN_PLAN.json](../../../runs/TASK-043/run_20261218_075333_197eb8/RUN_PLAN.json) | Frozen pre-execution plan | `3ac4d3fc3bf2e24e…` |
| [REPORT.md](REPORT.md) | Run scientific report | `325e5f9541bf63bc…` |
| [selection_seal.json](selection_seal.json) | Selection seal | `95bb774af68de8e2…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage record | `20f8124963082416…` |
| [observations.csv](artifacts/sha256-c6323db07ccf2ead-3e5f7135_agent-scientist_20261218T075333Z_197eb8_inkling_unreported.csv) | Normalized scientific artifact (`sha256-c6323db07ccf2ead-3e5f7135_agent-scientist_20261218T075333Z_197eb8_inkling_unreported.csv`) | `c6323db07ccf2ead…` |
| [selection.csv](artifacts/sha256-16d352ebcad822e2-bc803f2a_agent-scientist_20261218T075333Z_197eb8_inkling_unreported.csv) | Normalized scientific artifact (`sha256-16d352ebcad822e2-bc803f2a_agent-scientist_20261218T075333Z_197eb8_inkling_unreported.csv`) | `16d352ebcad822e2…` |
