# MCL1 inhibitor optimization — archived reference run

Independent de novo lead optimization investigation for human MCL1 small-molecule inhibitors (UniProt Q07820, Homo sapiens, 350 aa). Archive of the source investigation executed per the original task.

See the [task](tasks/TASK-001-independent-mcl1-inhibitor-optimization/task.md), [configuration](config/tasks/TASK-001.json), [benchmark](benchmark/definitions/BM-001/README.md), [run record](runs/TASK-001/RUN-001/run.json), or [results](results/TASK-001/RUN-001/REPORT.md).

See the [environment specification](ENVIRONMENT_SPEC.md), [status](STATUS.md), and [models and tools](MODELS_AND_TOOLS.md).

## Setup

The environment is an archived reference run, not a standalone executable pipeline. Reviewing the packaged results requires no scientific dependencies. To rerun the archive-integrity verifier from the repository root:

```sh
python environments/mcl1-inhibitor-optimization/scripts/verify_archived_run.py
```

The verifier is read-only and requires Python 3 with its standard library. It checks the stored filename components, the configuration hash, the artifact SHA-256 hashes and bytes, the evaluation record, and the provenance file. A successful run prints the checked counts and exits with status 0.

Re-executing the original models, Boltzmann global_ic50 predictions, or AutoDock Vina docking would require the historical execution environment and dependencies listed in the [original evidence manifest](runs/TASK-001/RUN-001/input/manifest.json) and are not packaged in this repository.

## Capabilities and limitations

The environment provides archived computational optimization, Boltzmann global_ic50 affinity predictions, and AutoDock Vina docking of 50 candidates + MIM1 into 2PQK (human Mcl-1 + Bim BH3, 2.00 Å). It does not provide experimental validation, co-crystal structures, or experimental potency data. The verifier rechecks recorded SHA-256 hashes, counts, and stored metrics; it does not recompute docking poses or re-execute the original models.

## Tests

Negative tests for the verifier live in [`tests/test_verify_archived_run.py`](tests/test_verify_archived_run.py). They copy the environment into a temporary directory, corrupt one aspect (artifact hash, missing file, task/run identity mismatch, artifact mapping, endpoint status), and assert the verifier exits non-zero with a clear FAIL message.

## Execution and verification

The archived run is available as a completed reference record. The verification command above is the intended execution step for this repository; it does not reproduce the original predictions. Original runtime start and completion timestamps, the source Git revision, and the resolved runtime configuration hash are unavailable and are documented in the [run record](runs/TASK-001/RUN-001/run.json).
