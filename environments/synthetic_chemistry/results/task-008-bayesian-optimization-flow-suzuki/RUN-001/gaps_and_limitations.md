# Task 008 - Bayesian Optimization Flow Suzuki: RUN-001 Gaps and Limitations

- Run ID: RUN-001 | Generated: 2026-12-21 11:35 UTC | Companion: `workflow_plan.md`, `run_log.md`, `summary.md`
- This file records what the run could NOT do, what it could not verify, and every known defect
  in inputs, tools and results. Nothing is repaired silently.

## Task-008 specific limitations

- **Flow chemistry is not representable.** The paper's protocol (1 mL PTFE coil, 10 psi BPR,
  biphasic THF/water, residence time) has no encoding path in `condition_recommendation`; the
  returned top-1 (PdCl2(PPh3)2/Na2CO3/dioxane, batch-style) contradicts the paper's actual
  Pd(OAc)2/PPh3 + aqueous NaOH flow system. The mismatch is a tool limitation, recorded not repaired.
- **No Bayesian-optimization tool.** The paper's BO campaign (BoTorch GP, LEI/UCB/PI acquisition,
  Minitab 17, 16-point fractional factorial) cannot be executed on the platform; only a plan sketch
  is provided. No surrogate model was fitted, no acquisition claimed.
- **Boronate polarity.** The declared pinacol boronate is absent from the retrosynthesis top-5;
  top routes use boronic acids/esters instead (boronate polarity noted in scoring.md).
- Route-count discrepancy: README cites 49 routes, the exported scoring JSON contains 25 trees.
  Both figures are recorded; the JSON is the primary artifact.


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


## Model reaction-classification inconsistency (added 2026-12-21)

Frozen retrosynthesis top-1 carries `reaction_name="negishi"`, but its building blocks are
4-bromotoluene + 2-cyanophenyl iodide (aryl bromide + aryl iodide) with no organozinc partner -
chemically a Suzuki-type C–C template. The model's reaction label is therefore internally
inconsistent with its own route chemistry. Recorded verbatim; classification fields are treated
as unreliable metadata, consistent with the uncalibrated-score limitation above.
