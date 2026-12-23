# Evaluation Report — `task_041_csr_salad_nad_p_h_cofactor_specificity_rev` / `run_20261214_130245_6b6f14`

## Evaluation metadata
- **Environment:** `enzyme-variant-optimization`
- **Task ID:** `task_041_csr_salad_nad_p_h_cofactor_specificity_rev`
- **Run ID:** `run_20261214_130245_6b6f14`
- **Configuration:** `agent-alone` · model `qwen4-35b` (`boltzmann_models`) · `goal_mode=False`
- **Evaluator:** Automated deterministic Tier-1 verifier (`scripts/enzyme_eval/auto_evaluate_run.py`), curated and reviewed by Rajesh Chowdary (`Rajesh-Nimmalapudi`)
- **Rubric version:** `four-stage-enzyme-auto-v1.0`
- **Evaluation status:** `completed` · **Verifier reward:** `0.0` · **Verifier success:** `False`

## Four-stage scores

| Stage | Classification | Regression (0–10) |
|---|---:|---:|
| `hypothesis_generation` | `1` | `7.0` |
| `workflow_planning` | `0` | `4.0` |
| `workflow_execution` | `0` | `0.0` |
| `outcome` | `0` | `0.0` |
| **Overall mean** | — | **2.8** |

## Verifier notes / reason codes

- `required_component_failed:tool_execution_and_anti_cheat`
- `tool_execution_and_anti_cheat:no_verified_completed_jobs`
- `domain_metrics:empty_selection_or_numeric_observations`

## Verifiable evidence & integrity

| Artifact | Role | SHA-256 (prefix) |
|---|---|---|
| [run.json](../../../runs/task_041_csr_salad_nad_p_h_cofactor_specificity_rev/run_20261214_130245_6b6f14/run.json) | Execution metadata | `c85bebdf8ed024ce…` |
| [jobs.json](../../../runs/task_041_csr_salad_nad_p_h_cofactor_specificity_rev/run_20261214_130245_6b6f14/jobs.json) | Recorded tool/script executions | `47c691e8d50ee5cc…` |
| [RUN_PLAN.json](../../../runs/task_041_csr_salad_nad_p_h_cofactor_specificity_rev/run_20261214_130245_6b6f14/RUN_PLAN.json) | Frozen pre-execution plan | `bab892957a680e15…` |
| [REPORT.md](REPORT.md) | Run scientific report | `795906dca44ac25f…` |
| [observations.csv](observations.csv) | Recorded observations | `23d24123a0471756…` |
| [selection.csv](selection.csv) | Selected candidates | `878b30d6919c6e44…` |
| [selection_seal.json](selection_seal.json) | Selection seal | `95f4633560b87405…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage record | `377ec15888661173…` |
