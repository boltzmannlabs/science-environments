# Imidazole crop protection

Independent computational assessment of 32 published imidazole derivatives. Start with the [task](tasks/TASK-001-independent-imidazole-crop-protection/task.md), [configuration](config/tasks/TASK-001.json), [benchmark](benchmark/definitions/BM-001/README.md), [run record](runs/TASK-001/RUN-20261126-001/run.json), [results](results/TASK-001/RUN-20261126-001/REPORT.md), or [evaluation record](results/TASK-001/RUN-20261126-001/evaluation.json).

See the [environment specification](ENVIRONMENT_SPEC.md), [status](STATUS.md), and [models and tools](MODELS_AND_TOOLS.md).

Run the [archive verification checks](results/TASK-001/RUN-20261126-001/VERIFICATION.md) to verify the packaged inputs, deliverables, and embedded evidence.

## Setup

The environment is an archived reference run, not a standalone executable pipeline. Reviewing the packaged results requires no scientific dependencies. To rerun the archive-integrity verifier from the repository root:

```sh
python environments/imidazole-crop-protection/scripts/verify_archived_run.py
```

The verifier is read-only and requires Python 3 with its standard library. It checks the embedded evidence hashes, artifact mappings, configuration and input hashes, identity joins, stored control gates, pose-score cross-checks, and environmental priorities. A successful run prints the checked counts and exits with status 0.

Re-executing the original models and docking workflows would require the historical execution environment and dependencies listed in the [original evidence manifest](results/TASK-001/RUN-20261126-001/artifacts/sha256-c31ba7190c1b2fc2_gpt-6.2-sol_20261126T065142Z_run-20261126-001_gpt-6.2-sol_compounds32_targets7.md), which are not packaged in this repository.

## Tests

Negative tests for the verifier live in [`tests/test_verify_archived_run.py`](tests/test_verify_archived_run.py). They copy the environment into a temporary directory, corrupt one aspect (artifact hash, missing file, task/run identity mismatch, artifact mapping, endpoint status), and assert the verifier exits non-zero with a clear `FAIL` message. Run them from the repository root:

```sh
python -m pytest environments/imidazole-crop-protection/tests/test_verify_archived_run.py -q
```

The tests require pytest; the verifier itself requires only the Python standard library.

## Execution and verification

The archived run is available as a completed reference record. The verification command above is the intended execution step for this repository; it does not reproduce the original predictions. Original runtime start and completion timestamps, the source Git revision, and the resolved runtime configuration hash are unavailable and are documented in the [run record](runs/TASK-001/RUN-20261126-001/run.json).

## Capabilities and limitations

The environment provides archived computational screening, activity, docking-control, and environmental assessments for the 32 Table S1 records, together with a benchmark review against the published paper. It does not provide experimental efficacy or environmental-safety validation. The verifier rechecks recorded RMSD and donor-distance gates and stored pose scores, but does not recompute them from coordinates or re-execute the original models. The benchmark's acceptance criteria and metric interpretation are defined in the [BM-001 protocol](benchmark/definitions/BM-001/README.md).
