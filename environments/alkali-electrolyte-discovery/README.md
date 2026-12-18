# Alkali-electrolyte discovery

Independent computational discovery and validation of alkali-metal battery electrolyte molecular candidates. Start with the [task](tasks/TASK-001-independent-alkali-metal-electrolyte-discovery/task.md), [configuration](config/tasks/TASK-001.json), [benchmark](benchmark/definitions/BM-001/README.md), [run record](runs/TASK-001/RUN-20261214-001/run.json), or [results](results/TASK-001/RUN-20261214-001/REPORT.md).

See the [environment specification](ENVIRONMENT_SPEC.md), [status](STATUS.md), and [models and tools](MODELS_AND_TOOLS.md).

Run the [archive verification checks](results/TASK-001/RUN-20261214-001/VERIFICATION.md) to verify the packaged inputs, deliverables, and embedded evidence.

## Setup

The environment is an archived reference run, not a standalone executable pipeline. Reviewing the packaged results requires no scientific dependencies. To rerun the archive-integrity verifier from the repository root:

```sh
python environments/alkali-electrolyte-discovery/scripts/verify_archived_run.py
```

The verifier is read-only and requires Python 3 with its standard library. It checks the stored filename components and mappings, the configuration hash, the artifact SHA-256 hashes and bytes, the screening counts, the evaluation record, and the provenance file. A successful run prints the checked counts and exits with status 0.

Re-executing the original models, screening, or quantum chemistry would require the historical execution environment and dependencies listed in the [original evidence manifest](results/TASK-001/RUN-20261214-001/artifacts/sha256-ece87d35f13236b3_python_20261213T204530Z_run-20261214-001_gpt-6.2-sol_deliverables-20261211.json) and are not packaged in this repository.

## Tests

Negative tests for the verifier live in [`tests/test_verify_archived_run.py`](tests/test_verify_archived_run.py). They copy the environment into a temporary directory, corrupt one aspect (artifact hash, missing file, task/run identity mismatch, artifact mapping, endpoint status), and assert the verifier exits non-zero with a clear `FAIL` message. Run them from the repository root:

```sh
python -m pytest environments/alkali-electrolyte-discovery/tests/test_verify_archived_run.py -q
```

The tests require pytest; the verifier itself requires only the Python standard library.

## Execution and verification

The archived run is available as a completed reference record. The verification command above is the intended execution step for this repository; it does not reproduce the original predictions. Original runtime start and completion timestamps, the source Git revision, and the resolved runtime configuration hash are unavailable and are documented in the [run record](runs/TASK-001/RUN-20261214-001/run.json).

## Capabilities and limitations

The environment provides archived computational screening, ML surrogates, high-accuracy thermochemical validation, solvation, ion coordination, GW spot-check, and integrated candidate ranking for the source investigation. It does not provide experimental validation, conductivity, viscosity, salt solubility, SEI formation, cycling, or safety assessment. The verifier rechecks recorded SHA-256 hashes, counts, and stored metrics; it does not recompute coordinate-derived RMSD or re-execute the original models. The benchmark's acceptance criteria and metric interpretation are defined in the [BM-001 protocol](benchmark/definitions/BM-001/README.md).
