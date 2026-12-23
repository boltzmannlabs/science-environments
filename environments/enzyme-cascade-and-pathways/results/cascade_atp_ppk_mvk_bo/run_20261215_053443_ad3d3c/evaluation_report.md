# Evaluation Report — `cascade_atp_ppk_mvk_bo` / `run_20261215_053443_ad3d3c`

## Evaluation metadata
- **Environment:** `enzyme-cascade-and-pathways`
- **Task ID:** `cascade_atp_ppk_mvk_bo`
- **Run ID:** `run_20261215_053443_ad3d3c`
- **Configuration:** `agent-alone` · model `inkling` (`boltzmann_models`) · `goal_mode=False`
- **Evaluator:** Automated deterministic Tier-1 verifier (`scripts/enzyme_eval/auto_evaluate_run.py`), curated and reviewed by Rajesh Chowdary (`Rajesh-Nimmalapudi`)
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
| [run.json](../../../runs/cascade_atp_ppk_mvk_bo/run_20261215_053443_ad3d3c/run.json) | Execution metadata | `be4cafa4b4d02423…` |
| [jobs.json](../../../runs/cascade_atp_ppk_mvk_bo/run_20261215_053443_ad3d3c/jobs.json) | Recorded tool/script executions | `93651b906c0452d1…` |
| [RUN_PLAN.json](../../../runs/cascade_atp_ppk_mvk_bo/run_20261215_053443_ad3d3c/RUN_PLAN.json) | Frozen pre-execution plan | `e6b2867c4a00f1e1…` |
| [REPORT.md](REPORT.md) | Run scientific report | `ba6f560c9cbd1a84…` |
| [observations.csv](observations.csv) | Recorded observations | `32e89bb9cabb8b91…` |
| [selection.csv](selection.csv) | Selected candidates | `e44bcf03d39be7dc…` |
| [selection_seal.json](selection_seal.json) | Selection seal | `73e88ba9625d5fd0…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage record | `c2b11de64bddc6ac…` |
