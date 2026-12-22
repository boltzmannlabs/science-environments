# Verification evidence

The [verification record](artifacts/sha256-ece87d35f13236b3_python_20261213T204530Z_run-20261214-001_gpt-6.2-sol_deliverables-20261211.json) is the byte-preserved output of the original run's verification script. The [next-stage verification record](artifacts/sha256-49216da2a5a19341_python_20261214T091610Z_run-20261214-001_gpt-6.2-sol_next-stage-N1-N5.json) confirms 19/19 next-stage deliverables present with SHA-256 hashes, all four next-stage jobs exited 0, and original artifact mtimes unchanged. The [provenance record](provenance.json) supplies both SHA-256 digests and the artifact locations.

## Repeat the repository checks

From the repository root, run this read-only command. It requires Python 3 and uses its standard library.

```sh
python environments/alkali-electrolyte-discovery/scripts/verify_archived_run.py
```

The verifier checks stored filename components and mappings, the configuration hash, the artifact SHA-256 hashes and bytes, identity joins between the run record, provenance, and input manifest, the evaluation record, and the screening counts from the byte-matched screen counts. A successful run prints the checked counts and exits with status 0.

The verifier rechecks recorded SHA-256 hashes and stored counts; it does not recompute coordinate-derived RMSD, re-execute the original models, or re-run the quantum chemistry. Re-execution would require the historical execution environment and dependencies described in the original evidence manifest. The [run record](../../../runs/TASK-001/RUN-20261214-001/run.json) documents which original runtime metadata remain unavailable.
