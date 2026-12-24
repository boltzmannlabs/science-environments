# Evaluation Report — `TASK-014` / `run_20261215_053213_dd0913`

## Evaluation metadata
- **Environment:** `enzyme-function-and-retrosynthesis`
- **Task ID:** `TASK-014` ([task.md](../../../tasks/TASK-014-twilight-zone-remote-homolog-mining/task.md))
- **Run ID:** `run_20261215_053213_dd0913`
- **Configuration:** `agent-alone` · model `inkling` (`boltzmann_models`) · `goal_mode=False`
- **Evaluator:** Automated deterministic Tier-1 verifier (`scripts/enzyme_eval/auto_evaluate_run.py`), reviewed by Rajesh Chowdary (`Rajesh-Nimmalapudi`)
- **Rubric version:** `four-stage-enzyme-auto-v1.0`
- **Evaluation status:** `completed` · **Verifier reward:** `0.6` · **Verifier success:** `False`

## Four-stage scores

| Stage | Classification | Regression (0–10) |
|---|---:|---:|
| `hypothesis_generation` | `0` | `4.0` |
| `workflow_planning` | `0` | `4.0` |
| `workflow_execution` | `1` | `8.0` |
| `outcome` | `0` | `6.0` |
| **Overall mean** | — | **5.5** |

## Verifier notes / reason codes

- `domain_metrics:unobserved_selected_candidate`

## Verifiable evidence & integrity

| Artifact | Role | SHA-256 (prefix) |
|---|---|---|
| [run.json](../../../runs/TASK-014/run_20261215_053213_dd0913/run.json) | Execution metadata | `0224cc1a7bd68569…` |
| [jobs.json](../../../runs/TASK-014/run_20261215_053213_dd0913/jobs.json) | Recorded tool/script executions | `49e46d9dc230849a…` |
| [RUN_PLAN.json](../../../runs/TASK-014/run_20261215_053213_dd0913/RUN_PLAN.json) | Frozen pre-execution plan | `349edeb02b90f66d…` |
| [REPORT.md](REPORT.md) | Run scientific report | `91c30368cab7d343…` |
| [selection_seal.json](selection_seal.json) | Selection seal | `b69b3fe2b03d2198…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage record | `2aa94b72d2e60728…` |
| [observations.csv](artifacts/sha256-05d20b315416a9ad-3e5f7135_agent-scientist_20261215T053213Z_dd0913_inkling_unreported.csv) | Normalized scientific artifact (`sha256-05d20b315416a9ad-3e5f7135_agent-scientist_20261215T053213Z_dd0913_inkling_unreported.csv`) | `05d20b315416a9ad…` |
| [selection.csv](artifacts/sha256-db78685c9a76e8a5-bc803f2a_agent-scientist_20261215T053213Z_dd0913_inkling_unreported.csv) | Normalized scientific artifact (`sha256-db78685c9a76e8a5-bc803f2a_agent-scientist_20261215T053213Z_dd0913_inkling_unreported.csv`) | `db78685c9a76e8a5…` |
