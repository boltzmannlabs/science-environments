# Evaluation Report — `TASK-008` / `run_20261215_053213_283c4c`

## Evaluation metadata
- **Environment:** `enzyme-function-and-retrosynthesis`
- **Task ID:** `TASK-008` ([task.md](../../../tasks/TASK-008-mcsa-catalytic-residue-localization/task.md))
- **Run ID:** `run_20261215_053213_283c4c`
- **Configuration:** `agent-alone` · model `inkling` (`boltzmann_models`) · `goal_mode=False`
- **Evaluator:** Automated deterministic Tier-1 verifier (`scripts/enzyme_eval/auto_evaluate_run.py`), reviewed by Rajesh Chowdary (`Rajesh-Nimmalapudi`)
- **Rubric version:** `four-stage-enzyme-auto-v1.0`
- **Evaluation status:** `completed` · **Verifier reward:** `0.6` · **Verifier success:** `False`

## Four-stage scores

| Stage | Classification | Regression (0–10) |
|---|---:|---:|
| `hypothesis_generation` | `0` | `4.0` |
| `workflow_planning` | `1` | `7.0` |
| `workflow_execution` | `1` | `8.0` |
| `outcome` | `0` | `6.0` |
| **Overall mean** | — | **6.2** |

## Verifier notes / reason codes

- `domain_metrics:unobserved_selected_candidate`

## Verifiable evidence & integrity

| Artifact | Role | SHA-256 (prefix) |
|---|---|---|
| [run.json](../../../runs/TASK-008/run_20261215_053213_283c4c/run.json) | Execution metadata | `375408feb80d56d1…` |
| [jobs.json](../../../runs/TASK-008/run_20261215_053213_283c4c/jobs.json) | Recorded tool/script executions | `eba7cbbc52b970e0…` |
| [RUN_PLAN.json](../../../runs/TASK-008/run_20261215_053213_283c4c/RUN_PLAN.json) | Frozen pre-execution plan | `a4564221695522dd…` |
| [REPORT.md](REPORT.md) | Run scientific report | `eb19a9b04b48f53b…` |
| [selection_seal.json](selection_seal.json) | Selection seal | `e5b5224bf061552e…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage record | `d4dd1d957a40e06e…` |
| [observations.csv](artifacts/sha256-94bc0f1eac0775bc-3e5f7135_agent-scientist_20261215T053213Z_283c4c_inkling_unreported.csv) | Normalized scientific artifact (`sha256-94bc0f1eac0775bc-3e5f7135_agent-scientist_20261215T053213Z_283c4c_inkling_unreported.csv`) | `94bc0f1eac0775bc…` |
| [selection.csv](artifacts/sha256-60d02d433f9072f1-bc803f2a_agent-scientist_20261215T053213Z_283c4c_inkling_unreported.csv) | Normalized scientific artifact (`sha256-60d02d433f9072f1-bc803f2a_agent-scientist_20261215T053213Z_283c4c_inkling_unreported.csv`) | `60d02d433f9072f1…` |
