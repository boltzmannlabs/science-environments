# Evaluation Report — `task_024_seq2phopt_2_0_acid_resistance_point_mutati` / `run_20261218_075325_a22138`

## Evaluation metadata
- **Environment:** `enzyme-variant-optimization`
- **Task ID:** `task_024_seq2phopt_2_0_acid_resistance_point_mutati`
- **Run ID:** `run_20261218_075325_a22138`
- **Configuration:** `agent-alone` · model `inkling` (`boltzmann_models`) · `goal_mode=False`
- **Evaluator:** Automated deterministic Tier-1 verifier (`scripts/enzyme_eval/auto_evaluate_run.py`), curated and reviewed by Rajesh Chowdary (`Rajesh-Nimmalapudi`)
- **Rubric version:** `four-stage-enzyme-auto-v1.0`
- **Evaluation status:** `completed` · **Verifier reward:** `1.0` · **Verifier success:** `True`

## Four-stage scores

| Stage | Classification | Regression (0–10) |
|---|---:|---:|
| `hypothesis_generation` | `0` | `4.0` |
| `workflow_planning` | `1` | `7.0` |
| `workflow_execution` | `1` | `8.0` |
| `outcome` | `1` | `10.0` |
| **Overall mean** | — | **7.2** |

## Verifiable evidence & integrity

| Artifact | Role | SHA-256 (prefix) |
|---|---|---|
| [run.json](../../../runs/task_024_seq2phopt_2_0_acid_resistance_point_mutati/run_20261218_075325_a22138/run.json) | Execution metadata | `5c1b3ce9609d8f13…` |
| [jobs.json](../../../runs/task_024_seq2phopt_2_0_acid_resistance_point_mutati/run_20261218_075325_a22138/jobs.json) | Recorded tool/script executions | `0f213f2f202f64a2…` |
| [RUN_PLAN.json](../../../runs/task_024_seq2phopt_2_0_acid_resistance_point_mutati/run_20261218_075325_a22138/RUN_PLAN.json) | Frozen pre-execution plan | `bbfa3e77b591f948…` |
| [REPORT.md](REPORT.md) | Run scientific report | `e3385673161f46c0…` |
| [observations.csv](observations.csv) | Recorded observations | `5bcfefd7d3aa22ea…` |
| [selection.csv](selection.csv) | Selected candidates | `02de85605a6480ed…` |
| [selection_seal.json](selection_seal.json) | Selection seal | `d890e17474575575…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage record | `87345d42bf4edc47…` |
