# Task 010 - Adagrasib Second-Generation Process: RUN-001 Gaps and Limitations

- Run ID: RUN-001 | Generated: 2026-12-21 11:35 UTC | Companion: `workflow_plan.md`, `run_log.md`, `summary.md`
- This file records what the run could NOT do, what it could not verify, and every known defect
  in inputs, tools and results. Nothing is repaired silently.

## Task-010 specific limitations

- **Paper-vs-model separation (enforced).** The tool predicts 47.94% (T3P, 0-10 C); Chen et al.
  report 85% isolated for adagrasib via T3P + sodium (fluoro)acrylate salt. These are never
  numerically compared; the alignment (T3P both sides, low-temperature activation) is qualitative.
- **Coupling-agent screen impossible.** The condition job returned T3P-based candidates only;
  carbodiimide/uronium alternatives from process chemistry cannot be ranked from one job.
- **Warhead impurity flag.** Impurity job returned 22 candidates including warhead
  dimer/oligomer and Michael-adduct classes (recorded at poll time); no structures were validated
  against experimental impurity standards (none exist in this run).
- **Crystallization / genotoxic-control / economics dimensions** are plan-only (no tools).
- Retro path costs (143.11 vs 400.11) are model units of unknown scale; ordering only.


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

