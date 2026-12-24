# Evaluation Report — `TASK-001` / `run_20261215_053443_ad3d3c`

## Evaluation metadata
- **Environment:** `enzyme-cascade-and-pathways`
- **Task ID:** `TASK-001` ([task.md](../../../tasks/TASK-001-ppk-mvk-atp-regeneration-cascade/task.md))
- **Run ID:** `run_20261215_053443_ad3d3c`
- **Configuration:** `agent-alone` · model `inkling` (`boltzmann_models`) · `goal_mode=False`
- **Evaluator:** Automated deterministic Tier-1 verifier (`scripts/enzyme_eval/auto_evaluate_run.py`), reviewed by Rajesh Chowdary (`Rajesh-Nimmalapudi`)
- **Rubric version:** `four-stage-enzyme-auto-v1.0`
- **Evaluation status:** `completed` · **Verifier reward:** `0.6` · **Verifier success:** `False`

## Four-stage scores

| Stage | Classification | Regression (0–10) |
|---|---:|---:|
| `hypothesis_generation` | `0` | `5.0` |
| `workflow_planning` | `1` | `7.0` |
| `workflow_execution` | `1` | `8.0` |
| `outcome` | `0` | `6.0` |
| **Overall mean** | — | **6.5** |

## Verifier notes / reason codes

- `domain_metrics:unobserved_selected_candidate`

## Verifiable evidence & integrity

| Artifact | Role | SHA-256 (prefix) |
|---|---|---|
| [run.json](../../../runs/TASK-001/run_20261215_053443_ad3d3c/run.json) | Execution metadata | `3bf4e25fd2d02ee9…` |
| [jobs.json](../../../runs/TASK-001/run_20261215_053443_ad3d3c/jobs.json) | Recorded tool/script executions | `93651b906c0452d1…` |
| [RUN_PLAN.json](../../../runs/TASK-001/run_20261215_053443_ad3d3c/RUN_PLAN.json) | Frozen pre-execution plan | `e6b2867c4a00f1e1…` |
| [REPORT.md](REPORT.md) | Run scientific report | `ba6f560c9cbd1a84…` |
| [selection_seal.json](selection_seal.json) | Selection seal | `73e88ba9625d5fd0…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage record | `df59a0da9232f944…` |
| [observations.csv](artifacts/sha256-32e89bb9cabb8b91-3e5f7135_agent-scientist_20261215T053443Z_ad3d3c_inkling_unreported.csv) | Normalized scientific artifact (`sha256-32e89bb9cabb8b91-3e5f7135_agent-scientist_20261215T053443Z_ad3d3c_inkling_unreported.csv`) | `32e89bb9cabb8b91…` |
| [selection.csv](artifacts/sha256-e44bcf03d39be7dc-bc803f2a_agent-scientist_20261215T053443Z_ad3d3c_inkling_unreported.csv) | Normalized scientific artifact (`sha256-e44bcf03d39be7dc-bc803f2a_agent-scientist_20261215T053443Z_ad3d3c_inkling_unreported.csv`) | `e44bcf03d39be7dc…` |
