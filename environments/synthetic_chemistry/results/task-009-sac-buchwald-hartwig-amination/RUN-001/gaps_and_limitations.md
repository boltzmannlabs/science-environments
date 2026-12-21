# Task 009 - SAC Buchwald-Hartwig Amination: RUN-001 Gaps and Limitations

- Run ID: RUN-001 | Generated: 2026-12-21 11:35 UTC | Companion: `workflow_plan.md`, `run_log.md`, `summary.md`
- This file records what the run could NOT do, what it could not verify, and every known defect
  in inputs, tools and results. Nothing is repaired silently.

## Task-009 specific limitations

- **Input-spec bug (data-integrity finding).** The README declares "morpholine" with SMILES
  `C1CCOCC1`, which is tetrahydropyran/oxane (C5H10O, no N; PubChem CID 8894 vs morpholine CID 8083,
  C4H9NO). The frozen 2026-12-08 forward job therefore ran on oxane and returned 2-phenyloxane
  (C-C arylation) - a *correct* answer to the wrong question. The README itself records this as a
  genuine tool limitation for this heteroatom-coupling pair; the frozen record is preserved verbatim.
- **Corrected re-run (2026-12-21).** With true morpholine (`C1COCCN1`), doc_id
  `6b290b20316258ab12f543d4`: top-1 N-phenylmorpholine, exact match, score 1, feasibility 0.999.
  Both records are reported side by side; the corrected run does not overwrite the frozen one.
- **Condition recommendation failed** (Inkling timeout; ChemDFM-v2 no-CUDA) - same platform
  limitation as task-007 frozen run.
- **Heterogeneous catalyst (Pd1@C3N4)** in the literature anchor has no encoder; disclosure-only.
- I > Br > Cl leaving-group trend: single-pair jobs only; the trend is literature context, not
  tool-tested here.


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

