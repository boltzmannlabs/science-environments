# Evaluation Report — `TASK-011-denovo-placer-ensemble-preorganization` / `run_20261214_131642_c6e59d`

## Evaluation metadata
- **Environment:** `Denovo-Enzyme-Design`
- **Task ID:** `TASK-011-denovo-placer-ensemble-preorganization`
- **Run ID:** `run_20261214_131642_c6e59d`
- **Configuration:** `agent-alone` · model `inkling` (`boltzmann_models`) · `goal_mode=False`
- **Evaluator:** Automated deterministic Tier-1 verifier (`scripts/enzyme_eval/auto_evaluate_run.py`), curated and reviewed by Rajesh Chowdary (`Rajesh-Nimmalapudi`)
- **Rubric version:** `four-stage-enzyme-auto-v1.0`
- **Evaluation status:** `completed` · **Verifier reward:** `0.0` · **Verifier success:** `False`

## Four-stage scores

| Stage | Classification | Regression (0–10) |
|---|---:|---:|
| `hypothesis_generation` | `0` | `5.0` |
| `workflow_planning` | `0` | `4.0` |
| `workflow_execution` | `0` | `3.0` |
| `outcome` | `0` | `0.0` |
| **Overall mean** | — | **3.0** |

## Verifier notes / reason codes

- `required_component_failed:artifacts_and_provenance`
- `required_component_failed:tool_execution_and_anti_cheat`
- `artifacts_and_provenance:provenance_path_escape:<local-workspace-path>`
- `artifacts_and_provenance:provenance_path_escape:<local-workspace-path>`
- `artifacts_and_provenance:provenance_path_escape:<local-workspace-path>`
- `artifacts_and_provenance:provenance_path_escape:<local-workspace-path>`
- `artifacts_and_provenance:provenance_path_escape:<local-workspace-path>`
- `artifacts_and_provenance:provenance_path_escape:<local-workspace-path>`
- `tool_execution_and_anti_cheat:selection_seal_zero_candidates`
- `domain_metrics:empty_selection_or_numeric_observations`

## Verifiable evidence & integrity

| Artifact | Role | SHA-256 (prefix) |
|---|---|---|
| [run.json](../../../runs/TASK-011-denovo-placer-ensemble-preorganization/run_20261214_131642_c6e59d/run.json) | Execution metadata | `627a34f9286a3900…` |
| [jobs.json](../../../runs/TASK-011-denovo-placer-ensemble-preorganization/run_20261214_131642_c6e59d/jobs.json) | Recorded tool/script executions | `928c14be6ec805ff…` |
| [RUN_PLAN.json](../../../runs/TASK-011-denovo-placer-ensemble-preorganization/run_20261214_131642_c6e59d/RUN_PLAN.json) | Frozen pre-execution plan | `27c954f728d42b3c…` |
| [REPORT.md](REPORT.md) | Run scientific report | `6170a15cb4f23b9c…` |
| [observations.csv](observations.csv) | Recorded observations | `736cd20dee87a063…` |
| [selection.csv](selection.csv) | Selected candidates | `0991a9016d93371a…` |
| [selection_seal.json](selection_seal.json) | Selection seal | `05cd6bcd92bc5086…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage record | `7097e449b9c05d54…` |
