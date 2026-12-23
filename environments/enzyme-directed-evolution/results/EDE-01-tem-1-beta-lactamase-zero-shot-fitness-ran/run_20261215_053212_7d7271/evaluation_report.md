# Evaluation Report — `EDE-01-tem-1-beta-lactamase-zero-shot-fitness-ran` / `run_20261215_053212_7d7271`

## Evaluation metadata
- **Environment:** `enzyme-directed-evolution`
- **Task ID:** `EDE-01-tem-1-beta-lactamase-zero-shot-fitness-ran`
- **Run ID:** `run_20261215_053212_7d7271`
- **Configuration:** `agent-alone` · model `inkling` (`boltzmann_models`) · `goal_mode=False`
- **Evaluator:** Automated deterministic Tier-1 verifier (`scripts/enzyme_eval/auto_evaluate_run.py`), curated and reviewed by Rajesh Chowdary (`Rajesh-Nimmalapudi`)
- **Rubric version:** `four-stage-enzyme-auto-v1.0`
- **Evaluation status:** `completed` · **Verifier reward:** `1.0` · **Verifier success:** `True`

## Four-stage scores

| Stage | Classification | Regression (0–10) |
|---|---:|---:|
| `hypothesis_generation` | `0` | `6.0` |
| `workflow_planning` | `0` | `4.0` |
| `workflow_execution` | `1` | `8.0` |
| `outcome` | `1` | `10.0` |
| **Overall mean** | — | **7.0** |

## Verifiable evidence & integrity

| Artifact | Role | SHA-256 (prefix) |
|---|---|---|
| [run.json](../../../runs/EDE-01-tem-1-beta-lactamase-zero-shot-fitness-ran/run_20261215_053212_7d7271/run.json) | Execution metadata | `63c5b330050800b0…` |
| [jobs.json](../../../runs/EDE-01-tem-1-beta-lactamase-zero-shot-fitness-ran/run_20261215_053212_7d7271/jobs.json) | Recorded tool/script executions | `1e4249361d3a983c…` |
| [RUN_PLAN.json](../../../runs/EDE-01-tem-1-beta-lactamase-zero-shot-fitness-ran/run_20261215_053212_7d7271/RUN_PLAN.json) | Frozen pre-execution plan | `3b64bd6e28c45402…` |
| [REPORT.md](REPORT.md) | Run scientific report | `a4f18f0ec485f6fe…` |
| [observations.csv](observations.csv) | Recorded observations | `57c6b96b8a4afd56…` |
| [selection.csv](selection.csv) | Selected candidates | `e2dd0b0cda08162d…` |
| [selection_seal.json](selection_seal.json) | Selection seal | `0b63faa69255d79d…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage record | `be996afccfb5d159…` |
