# Review disposition addendum — RR-PROV-01 and RR-PROV-02

Reviewer: monoclonal-evidence-reviewer-v2, native leaf `sa-0-008b2b23`, verdict
`accept_with_notes`, blockers=[]. Two traceability notes were recorded; neither changes a
numeric result.

## RR-PROV-01 (results digest)
The review brief stated results digest `eb8d34d8dbf465e29344afaefffc96c84c3bf493aeb3449f7367c13db90ba823`.
That value is the ledger's `results_sha256`, a hash computed by the ledger over the registered
result-evidence snapshot; it is intentionally not the sha256 of any single file, which is why a
per-file search could not locate it. The current authoritative ledger (run_006) returns this
same results digest at `check-complete`; the scientific artifacts are unchanged.

## RR-PROV-02 (run.json byte identity)
The canonical `run.json` in the published results directory has sha256
`eee3857e01af8a2f3928ea4efffabdf3439ed79cf47dfe6ddd168426a06fd6bb` at the time of review; the packaging
evidence recorded an earlier generated copy whose `created_at_utc` timestamp differed and whose
`ledger_root` pointed to the working ledger run_004 while the final authoritative ledger is
run_006. Only generated provenance metadata/timestamps differ; all scientific fields (inputs,
scores, counts, correlation values, endpoints, failure records) are byte-identical. This is a
documentation difference, not a re-baselining of a validated scientific result.

Disposition: notes accepted; no stage revalidation or scientific recomputation. All measured
values stand as reviewed.
