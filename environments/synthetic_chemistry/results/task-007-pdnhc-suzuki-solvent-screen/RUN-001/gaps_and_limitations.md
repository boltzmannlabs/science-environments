# Task 007 - Pd/NHC Suzuki Solvent Screen: RUN-001 Gaps and Limitations

- Run ID: RUN-001 | Generated: 2026-12-21 11:35 UTC | Companion: `workflow_plan.md`, `run_log.md`, `summary.md`
- This file records what the run could NOT do, what it could not verify, and every known defect
  in inputs, tools and results. Nothing is repaired silently.

## Task-007 specific limitations

- **Condition recommendation failed twice** (frozen 2026-12-08: Inkling/ChemDFM-v2 fabricated
  solvent quantities; re-run 2026-12-21: Inkling request timed out). ChemDFM-v2 fallback requires a
  CUDA GPU, absent on this host. `safe_to_retry: false` both times -> solvent-screen hypotheses
  (H5, H6) remain deferred/plan-level. This is the only task whose condition dimension produced no
  result at all.
- Retrosynthesis never ranked the exact supplied pair (aryl chloride + phenylboronic acid) top-5 in
  either run; the model prefers alternative polarity (aryl bromide/iodide partners) - consistent
  with known leaving-group bias, but it means route evidence for the *declared* pair is indirect.
- 28 vs 29 forward predictions between runs: prediction-set size is not stable across runs.


## Common limitations (all five tasks)

1. **No experimental data.** Nothing here was measured. All yields, scores and feasibilities are
   model-reported estimates or literature-reported values; neither class is ground truth for this run.
2. **Model-score semantics are undefined.** The retrosynthesis JSONs carry a top-level `score` field
   that is 0/absent for all observed top nodes; the quoted route scores (0.9999, 0.8915, 0.5545, ...)
   live in nested `scores` fields whose scale/semantics the platform does not document. They are
   recorded verbatim and never compared across models or tasks as if calibrated.
3. **No raw artifact for forward/condition/impurity jobs.** Only `retrosynthesis` exposes a signed
   download URL. The other job types were captured as sanitized top-level fields at poll time, with
   doc_id + job_name recorded for re-polling.
4. **Cross-run non-determinism.** Task-007's retrosynthesis returned polarity-flipped top routes
   between 2026-12-08 and 2026-12-21 (frozen top-0 pair appears as re-run top-1). Single-run
   retrosynthesis rankings are therefore treated as indicative, not decisive.
5. **Blinding was not formally applied.** The executor read the full task READMEs (including
   evaluator-reference and literature sections) before sub-execution; hypotheses were nevertheless
   ranked and annotated with outcomes against pre-declared criteria (hypotheses.md).
6. **Condition tool cannot encode process context.** No fields exist for flow geometry, pressure,
   residence time, phase ratio, or heterogeneous catalyst identity; several scoring dimensions are
   disclosure-only (see workflow_plan.md).
7. **One submission attempt was rejected for schema reasons** (`payload` key instead of
   `experiment_data`; missing `job_name`) before acceptance; no duplicate jobs were ever submitted
   for a given (task, job_type) pair beyond the deliberate 007 re-run and 009 corrected re-run.

