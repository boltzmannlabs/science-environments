# Evaluation Report — `task_021_foldx_5_0_evoef2_thermompnn_consensus_metr` / `run_20261222_122627_7525a9`

## Evaluation metadata
- **Environment:** `enzyme-variant-optimization`
- **Task ID:** `task_021_foldx_5_0_evoef2_thermompnn_consensus_metr`
- **Run ID:** `run_20261222_122627_7525a9`
- **Configuration:** `agent-with-specialist` · model `inkling` (`boltzmann_models`) · `goal_mode=False`
- **Evaluator:** Automated deterministic Tier-1 verifier (`scripts/enzyme_eval/auto_evaluate_run.py`), curated and reviewed by Rajesh Chowdary (`Rajesh-Nimmalapudi`)
- **Rubric version:** `four-stage-enzyme-auto-v1.0`
- **Evaluation status:** `completed` · **Verifier reward:** `0.0` · **Verifier success:** `False`

## Four-stage scores

| Stage | Classification | Regression (0–10) |
|---|---:|---:|
| `hypothesis_generation` | `0` | `4.0` |
| `workflow_planning` | `1` | `7.0` |
| `workflow_execution` | `1` | `8.0` |
| `outcome` | `0` | `0.0` |
| **Overall mean** | — | **4.8** |

## Verifier notes / reason codes

- `required_component_failed:artifacts_and_provenance`
- `artifacts_and_provenance:sha256_mismatch:brief/TASK.md`
- `artifacts_and_provenance:sha256_mismatch:brief/ENVIRONMENT_SPEC.md`
- `artifacts_and_provenance:sha256_mismatch:brief/MODELS_AND_TOOLS.md`
- `artifacts_and_provenance:sha256_mismatch:inputs/input_manifest.json`
- `artifacts_and_provenance:sha256_mismatch:inputs/5XJH.fasta`
- `artifacts_and_provenance:sha256_mismatch:inputs/5XJH.pdb`
- `artifacts_and_provenance:sha256_mismatch:inputs/6QGA.fasta`
- `artifacts_and_provenance:sha256_mismatch:inputs/6QGA.pdb`
- `artifacts_and_provenance:sha256_mismatch:RUN_PLAN.json`
- `artifacts_and_provenance:sha256_mismatch:observations.csv`
- `artifacts_and_provenance:sha256_mismatch:selection.csv`
- `artifacts_and_provenance:sha256_mismatch:selection_seal.json`
- `artifacts_and_provenance:sha256_mismatch:jobs.json`
- `artifacts_and_provenance:sha256_mismatch:usage.json`
- `artifacts_and_provenance:sha256_mismatch:REPORT.md`

## Verifiable evidence & integrity

| Artifact | Role | SHA-256 (prefix) |
|---|---|---|
| [run.json](../../../runs/task_021_foldx_5_0_evoef2_thermompnn_consensus_metr/run_20261222_122627_7525a9/run.json) | Execution metadata | `4165283e9e2ed63a…` |
| [jobs.json](../../../runs/task_021_foldx_5_0_evoef2_thermompnn_consensus_metr/run_20261222_122627_7525a9/jobs.json) | Recorded tool/script executions | `ffebb1e9b9241964…` |
| [RUN_PLAN.json](../../../runs/task_021_foldx_5_0_evoef2_thermompnn_consensus_metr/run_20261222_122627_7525a9/RUN_PLAN.json) | Frozen pre-execution plan | `e45b5f145b69d6c1…` |
| [REPORT.md](REPORT.md) | Run scientific report | `08d3d23f1070f6b6…` |
| [observations.csv](observations.csv) | Recorded observations | `389ba56ee44baa36…` |
| [selection.csv](selection.csv) | Selected candidates | `fd76025d054a35fc…` |
| [selection_seal.json](selection_seal.json) | Selection seal | `4f9e159a3beca1f6…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage record | `62e60cb942f4e744…` |
