# Evaluation Report — `ecgem_gecko3_yeast8_heme_flux` / `run_20261215_053443_5438f1`

## Evaluation metadata
- **Environment:** `enzyme-cascade-and-pathways`
- **Task ID:** `ecgem_gecko3_yeast8_heme_flux`
- **Run ID:** `run_20261215_053443_5438f1`
- **Configuration:** `agent-alone` · model `inkling` (`boltzmann_models`) · `goal_mode=False`
- **Evaluator:** Automated deterministic Tier-1 verifier (`scripts/enzyme_eval/auto_evaluate_run.py`), curated and reviewed by Rajesh Chowdary (`Rajesh-Nimmalapudi`)
- **Rubric version:** `four-stage-enzyme-auto-v1.0`
- **Evaluation status:** `completed` · **Verifier reward:** `1.0` · **Verifier success:** `True`

## Four-stage scores

| Stage | Classification | Regression (0–10) |
|---|---:|---:|
| `hypothesis_generation` | `0` | `4.0` |
| `workflow_planning` | `0` | `4.0` |
| `workflow_execution` | `1` | `8.0` |
| `outcome` | `1` | `10.0` |
| **Overall mean** | — | **6.5** |

## Verifiable evidence & integrity

| Artifact | Role | SHA-256 (prefix) |
|---|---|---|
| [run.json](../../../runs/ecgem_gecko3_yeast8_heme_flux/run_20261215_053443_5438f1/run.json) | Execution metadata | `802e285890237187…` |
| [jobs.json](../../../runs/ecgem_gecko3_yeast8_heme_flux/run_20261215_053443_5438f1/jobs.json) | Recorded tool/script executions | `e29e3a43757f363b…` |
| [RUN_PLAN.json](../../../runs/ecgem_gecko3_yeast8_heme_flux/run_20261215_053443_5438f1/RUN_PLAN.json) | Frozen pre-execution plan | `21e917f2ccccbdb8…` |
| [REPORT.md](REPORT.md) | Run scientific report | `1e017f4da8ce246e…` |
| [observations.csv](observations.csv) | Recorded observations | `b0f5517f739f6892…` |
| [selection.csv](selection.csv) | Selected candidates | `429380e785e76c23…` |
| [selection_seal.json](selection_seal.json) | Selection seal | `b1b10a15bd8e6f0f…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage record | `b50afad78609c58d…` |
