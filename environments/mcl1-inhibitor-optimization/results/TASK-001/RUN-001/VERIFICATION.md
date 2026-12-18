# Verification — TASK-001 / RUN-001 archived reference run

Reproducible validation evidence for the packaged archive. Commands are run from the repository root.

## Archive-integrity verifier

```sh
python environments/mcl1-inhibitor-optimization/scripts/verify_archived_run.py
```

Recorded output (2026-12-18):

```
PASS: 19 normalized artifact filenames and hashes
PASS: task/run identity consistent across run record, provenance, manifest, evaluation
PASS: reconstructed configuration hash and labeling verified
PASS: unavailable historical execution metadata classified with reasons
PASS: evaluation record valid (task TASK-001, run RUN-001)
```

Exit status: 0.

## Negative verifier tests

```sh
python -m pytest environments/mcl1-inhibitor-optimization/tests/test_verify_archived_run.py -q
```

Recorded output (2026-12-18):

```
................                                                         [100%]
16 passed in 1.32s
```

Exit status: 0.

The tests copy the environment into a temporary directory and corrupt one aspect at a time, asserting the verifier exits non-zero with a clear FAIL message. Covered corruptions:

- corrupted artifact content (hash/bytes mismatch)
- missing artifact file
- task-id mismatch between evaluation.json and the run record
- run-id mismatch between provenance.json and the run record
- incorrect artifact mapping (original_filename altered; artifact path swapped onto another artifact)
- invalid evaluation classification (outside {0, 1})
- invalid evaluation regression (outside 0-10)
- incomplete evaluation record (missing stage)
- invalid historical-metadata status (not classified as unavailable)
- missing historical-metadata reason (blank)
- unavailable metadata given a non-null value
- reconstructed configuration content changed (stored hash no longer matches)
- configuration not labeled as reconstructed (labeling check fires with hash kept consistent)
- provenance referencing benchmark-review.md as `evaluation_record`

The tests require pytest; the verifier itself requires only the Python standard library.

## Scope

The verifier rechecks recorded SHA-256 hashes, stored filename components, identity fields across the run record / provenance / input manifest / evaluation record, configuration labeling, historical-metadata classification, and evaluation-record shape. It does not re-execute the Boltzmann global_ic50 job, re-dock the ligands, or recompute protein-ligand interactions; re-execution would require the historical execution environment documented in the run record and is not packaged here.
