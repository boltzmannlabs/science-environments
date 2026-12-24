# Evaluation Report — `TASK-011` / `run_20261218_075458_0b105d`

## Evaluation metadata
- **Environment:** `Denovo-Enzyme-Design`
- **Task ID:** `TASK-011` ([task.md](../../../tasks/TASK-011-active-site-ensemble-preorganization/task.md))
- **Run ID:** `run_20261218_075458_0b105d`
- **Configuration:** `agent-with-specialist` · model `inkling` (`boltzmann_models`) · `goal_mode=False`
- **Evaluator:** Automated deterministic Tier-1 verifier (`scripts/enzyme_eval/auto_evaluate_run.py`), reviewed by Rajesh Chowdary (`Rajesh-Nimmalapudi`)
- **Rubric version:** `four-stage-enzyme-auto-v1.0`
- **Evaluation status:** `completed` · **Verifier reward:** `1.0` · **Verifier success:** `True`

## Four-stage scores

| Stage | Classification | Regression (0–10) |
|---|---:|---:|
| `hypothesis_generation` | `0` | `4.0` |
| `workflow_planning` | `0` | `4.0` |
| `workflow_execution` | `1` | `8.0` |
| `outcome` | `1` | `10.0` |
| **Overall mean** | — | **6.5** |

## Verifiable evidence & integrity

| Artifact | Role | SHA-256 (prefix) |
|---|---|---|
| [run.json](../../../runs/TASK-011/run_20261218_075458_0b105d/run.json) | Execution metadata | `df4be784450f0ab4…` |
| [jobs.json](../../../runs/TASK-011/run_20261218_075458_0b105d/jobs.json) | Recorded tool/script executions | `be73e1a343b4bcf4…` |
| [RUN_PLAN.json](../../../runs/TASK-011/run_20261218_075458_0b105d/RUN_PLAN.json) | Frozen pre-execution plan | `0863d267e99f141d…` |
| [REPORT.md](REPORT.md) | Run scientific report | `72efccac5767aa17…` |
| [selection_seal.json](selection_seal.json) | Selection seal | `79efe6470d957b8a…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage record | `a39b34e5ed19ef3b…` |
| [observations.csv](artifacts/sha256-c1be3de50e05c103-3e5f7135_agent-scientist_20261218T075458Z_0b105d_inkling_unreported.csv) | Normalized scientific artifact (`sha256-c1be3de50e05c103-3e5f7135_agent-scientist_20261218T075458Z_0b105d_inkling_unreported.csv`) | `c1be3de50e05c103…` |
| [selection.csv](artifacts/sha256-4232b0896555bc08-bc803f2a_agent-scientist_20261218T075458Z_0b105d_inkling_unreported.csv) | Normalized scientific artifact (`sha256-4232b0896555bc08-bc803f2a_agent-scientist_20261218T075458Z_0b105d_inkling_unreported.csv`) | `4232b0896555bc08…` |
