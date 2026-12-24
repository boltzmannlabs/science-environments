# Evaluation Report — `TASK-021` / `run_20261222_122627_7525a9`

## Evaluation metadata
- **Environment:** `enzyme-variant-optimization`
- **Task ID:** `TASK-021` ([task.md](../../../tasks/TASK-021-consensus-ddg-thermostability-screening/task.md))
- **Run ID:** `run_20261222_122627_7525a9`
- **Configuration:** `agent-with-specialist` · model `inkling` (`boltzmann_models`) · `goal_mode=False`
- **Evaluator:** Automated deterministic Tier-1 verifier (`scripts/enzyme_eval/auto_evaluate_run.py`), reviewed by Rajesh Chowdary (`Rajesh-Nimmalapudi`)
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
| [run.json](../../../runs/TASK-021/run_20261222_122627_7525a9/run.json) | Execution metadata | `1875f37930b8fcd2…` |
| [jobs.json](../../../runs/TASK-021/run_20261222_122627_7525a9/jobs.json) | Recorded tool/script executions | `ffebb1e9b9241964…` |
| [RUN_PLAN.json](../../../runs/TASK-021/run_20261222_122627_7525a9/RUN_PLAN.json) | Frozen pre-execution plan | `e45b5f145b69d6c1…` |
| [REPORT.md](REPORT.md) | Run scientific report | `08d3d23f1070f6b6…` |
| [selection_seal.json](selection_seal.json) | Selection seal | `4f9e159a3beca1f6…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage record | `b4ab6ff38a30c568…` |
| [observations.csv](artifacts/sha256-389ba56ee44baa36-3e5f7135_agent-scientist_20261222T122627Z_7525a9_inkling_unreported.csv) | Normalized scientific artifact (`sha256-389ba56ee44baa36-3e5f7135_agent-scientist_20261222T122627Z_7525a9_inkling_unreported.csv`) | `389ba56ee44baa36…` |
| [selection.csv](artifacts/sha256-fd76025d054a35fc-bc803f2a_agent-scientist_20261222T122627Z_7525a9_inkling_unreported.csv) | Normalized scientific artifact (`sha256-fd76025d054a35fc-bc803f2a_agent-scientist_20261222T122627Z_7525a9_inkling_unreported.csv`) | `fd76025d054a35fc…` |
