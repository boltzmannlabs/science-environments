# Evaluation Report — `ecgem_gecko3_yeast8_heme_flux` / `run_20261222_122649_f13964`

## Evaluation metadata
- **Environment:** `enzyme-cascade-and-pathways`
- **Task ID:** `ecgem_gecko3_yeast8_heme_flux`
- **Run ID:** `run_20261222_122649_f13964`
- **Configuration:** `agent-with-specialist` · model `inkling` (`boltzmann_models`) · `goal_mode=False`
- **Evaluator:** Automated deterministic Tier-1 verifier (`scripts/enzyme_eval/auto_evaluate_run.py`), curated and reviewed by Rajesh Chowdary (`Rajesh-Nimmalapudi`)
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
| [run.json](../../../runs/ecgem_gecko3_yeast8_heme_flux/run_20261222_122649_f13964/run.json) | Execution metadata | `a7b008077b9dd6af…` |
| [jobs.json](../../../runs/ecgem_gecko3_yeast8_heme_flux/run_20261222_122649_f13964/jobs.json) | Recorded tool/script executions | `033d5ed347bc8ded…` |
| [RUN_PLAN.json](../../../runs/ecgem_gecko3_yeast8_heme_flux/run_20261222_122649_f13964/RUN_PLAN.json) | Frozen pre-execution plan | `bb424314410239fd…` |
| [REPORT.md](REPORT.md) | Run scientific report | `fb57821ce70eccc2…` |
| [observations.csv](observations.csv) | Recorded observations | `e5ba087febe1e672…` |
| [selection.csv](selection.csv) | Selected candidates | `d7f2486791dd0bbd…` |
| [selection_seal.json](selection_seal.json) | Selection seal | `7867c906d9d1d170…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage record | `f20ff8f7eb8ce42a…` |
