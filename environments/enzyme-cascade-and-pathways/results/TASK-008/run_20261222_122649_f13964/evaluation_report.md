# Evaluation Report — `TASK-008` / `run_20261222_122649_f13964`

## Evaluation metadata
- **Environment:** `enzyme-cascade-and-pathways`
- **Task ID:** `TASK-008` ([task.md](../../../tasks/TASK-008-yeast-heme-proteome-flux-maximization/task.md))
- **Run ID:** `run_20261222_122649_f13964`
- **Configuration:** `agent-with-specialist` · model `inkling` (`boltzmann_models`) · `goal_mode=False`
- **Evaluator:** Automated deterministic Tier-1 verifier (`scripts/enzyme_eval/auto_evaluate_run.py`), reviewed by Rajesh Chowdary (`Rajesh-Nimmalapudi`)
- **Rubric version:** `four-stage-enzyme-auto-v1.0`
- **Evaluation status:** `completed` · **Verifier reward:** `0.0` · **Verifier success:** `False`

## Four-stage scores

| Stage | Classification | Regression (0–10) |
|---|---:|---:|
| `hypothesis_generation` | `0` | `5.0` |
| `workflow_planning` | `0` | `6.0` |
| `workflow_execution` | `1` | `8.0` |
| `outcome` | `0` | `0.0` |
| **Overall mean** | — | **4.8** |

## Verifier notes / reason codes

- `required_component_failed:artifacts_and_provenance`
- `artifacts_and_provenance:empty_provenance_artifacts`
- `domain_metrics:unobserved_selected_candidate`

## Verifiable evidence & integrity

| Artifact | Role | SHA-256 (prefix) |
|---|---|---|
| [run.json](../../../runs/TASK-008/run_20261222_122649_f13964/run.json) | Execution metadata | `0419e0f280cdcfab…` |
| [jobs.json](../../../runs/TASK-008/run_20261222_122649_f13964/jobs.json) | Recorded tool/script executions | `033d5ed347bc8ded…` |
| [RUN_PLAN.json](../../../runs/TASK-008/run_20261222_122649_f13964/RUN_PLAN.json) | Frozen pre-execution plan | `bb424314410239fd…` |
| [REPORT.md](REPORT.md) | Run scientific report | `fb57821ce70eccc2…` |
| [selection_seal.json](selection_seal.json) | Selection seal | `7867c906d9d1d170…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage record | `84f43a98aff4360e…` |
| [observations.csv](artifacts/sha256-e5ba087febe1e672-3e5f7135_agent-scientist_20261222T122649Z_f13964_inkling_unreported.csv) | Normalized scientific artifact (`sha256-e5ba087febe1e672-3e5f7135_agent-scientist_20261222T122649Z_f13964_inkling_unreported.csv`) | `e5ba087febe1e672…` |
| [selection.csv](artifacts/sha256-d7f2486791dd0bbd-bc803f2a_agent-scientist_20261222T122649Z_f13964_inkling_unreported.csv) | Normalized scientific artifact (`sha256-d7f2486791dd0bbd-bc803f2a_agent-scientist_20261222T122649Z_f13964_inkling_unreported.csv`) | `d7f2486791dd0bbd…` |
