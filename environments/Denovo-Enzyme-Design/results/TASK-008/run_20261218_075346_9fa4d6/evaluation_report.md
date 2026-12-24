# Evaluation Report — `TASK-008` / `run_20261218_075346_9fa4d6`

## Evaluation metadata
- **Environment:** `Denovo-Enzyme-Design`
- **Task ID:** `TASK-008` ([task.md](../../../tasks/TASK-008-ame-catalytic-motif-scaffolding/task.md))
- **Run ID:** `run_20261218_075346_9fa4d6`
- **Configuration:** `agent-alone` · model `inkling` (`boltzmann_models`) · `goal_mode=False`
- **Evaluator:** Automated deterministic Tier-1 verifier (`scripts/enzyme_eval/auto_evaluate_run.py`), reviewed by Rajesh Chowdary (`Rajesh-Nimmalapudi`)
- **Rubric version:** `four-stage-enzyme-auto-v1.0`
- **Evaluation status:** `completed` · **Verifier reward:** `0.0` · **Verifier success:** `False`

## Four-stage scores

| Stage | Classification | Regression (0–10) |
|---|---:|---:|
| `hypothesis_generation` | `0` | `4.0` |
| `workflow_planning` | `0` | `6.0` |
| `workflow_execution` | `0` | `0.0` |
| `outcome` | `0` | `0.0` |
| **Overall mean** | — | **2.5** |

## Verifier notes / reason codes

- `required_component_failed:tool_execution_and_anti_cheat`
- `tool_execution_and_anti_cheat:no_verified_completed_jobs`

## Verifiable evidence & integrity

| Artifact | Role | SHA-256 (prefix) |
|---|---|---|
| [run.json](../../../runs/TASK-008/run_20261218_075346_9fa4d6/run.json) | Execution metadata | `c8208f9179d7e8ab…` |
| [jobs.json](../../../runs/TASK-008/run_20261218_075346_9fa4d6/jobs.json) | Recorded tool/script executions | `4f41ed7fb5953ff9…` |
| [RUN_PLAN.json](../../../runs/TASK-008/run_20261218_075346_9fa4d6/RUN_PLAN.json) | Frozen pre-execution plan | `ffa3773c73be0d1c…` |
| [REPORT.md](REPORT.md) | Run scientific report | `d3c5c41f0e4ac241…` |
| [selection_seal.json](selection_seal.json) | Selection seal | `9d2042a6886cc145…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage record | `707588966b47949e…` |
| [observations.csv](artifacts/sha256-3f08c2bf3ce88c48-3e5f7135_agent-scientist_20261218T075346Z_9fa4d6_inkling_unreported.csv) | Normalized scientific artifact (`sha256-3f08c2bf3ce88c48-3e5f7135_agent-scientist_20261218T075346Z_9fa4d6_inkling_unreported.csv`) | `3f08c2bf3ce88c48…` |
| [selection.csv](artifacts/sha256-9ffcb3acf55a4bcd-bc803f2a_agent-scientist_20261218T075346Z_9fa4d6_inkling_unreported.csv) | Normalized scientific artifact (`sha256-9ffcb3acf55a4bcd-bc803f2a_agent-scientist_20261218T075346Z_9fa4d6_inkling_unreported.csv`) | `9ffcb3acf55a4bcd…` |
