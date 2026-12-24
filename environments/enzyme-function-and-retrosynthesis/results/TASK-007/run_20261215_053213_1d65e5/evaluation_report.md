# Evaluation Report — `TASK-007` / `run_20261215_053213_1d65e5`

## Evaluation metadata
- **Environment:** `enzyme-function-and-retrosynthesis`
- **Task ID:** `TASK-007` ([task.md](../../../tasks/TASK-007-standardized-ec-benchmark-comparison/task.md))
- **Run ID:** `run_20261215_053213_1d65e5`
- **Configuration:** `agent-alone` · model `inkling` (`boltzmann_models`) · `goal_mode=False`
- **Evaluator:** Automated deterministic Tier-1 verifier (`scripts/enzyme_eval/auto_evaluate_run.py`), reviewed by Rajesh Chowdary (`Rajesh-Nimmalapudi`)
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
| [run.json](../../../runs/TASK-007/run_20261215_053213_1d65e5/run.json) | Execution metadata | `ef06aa0177e33af5…` |
| [jobs.json](../../../runs/TASK-007/run_20261215_053213_1d65e5/jobs.json) | Recorded tool/script executions | `1157feb78ca4507e…` |
| [RUN_PLAN.json](../../../runs/TASK-007/run_20261215_053213_1d65e5/RUN_PLAN.json) | Frozen pre-execution plan | `14b47a504e52d38f…` |
| [REPORT.md](REPORT.md) | Run scientific report | `707c15d216067194…` |
| [selection_seal.json](selection_seal.json) | Selection seal | `f97a3991a1e0e9dc…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage record | `72a83911e0bcc028…` |
| [observations.csv](artifacts/sha256-b5d0ba707c7bf1f9-3e5f7135_agent-scientist_20261215T053213Z_1d65e5_inkling_unreported.csv) | Normalized scientific artifact (`sha256-b5d0ba707c7bf1f9-3e5f7135_agent-scientist_20261215T053213Z_1d65e5_inkling_unreported.csv`) | `b5d0ba707c7bf1f9…` |
| [selection.csv](artifacts/sha256-d5e6c1a0ac87c70d-bc803f2a_agent-scientist_20261215T053213Z_1d65e5_inkling_unreported.csv) | Normalized scientific artifact (`sha256-d5e6c1a0ac87c70d-bc803f2a_agent-scientist_20261215T053213Z_1d65e5_inkling_unreported.csv`) | `d5e6c1a0ac87c70d…` |
