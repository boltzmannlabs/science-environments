# Task 011 - Ceritinib DoE Scale-Up (SNAr): RUN-001 Gaps and Limitations

- Run ID: RUN-001 | Generated: 2026-12-21 11:35 UTC | Companion: `workflow_plan.md`, `run_log.md`, `summary.md`
- This file records what the run could NOT do, what it could not verify, and every known defect
  in inputs, tools and results. Nothing is repaired silently.

## Task-011 specific limitations

- **Isomer-label discrepancy (data-integrity finding).** README declares "2,4-dichloropyrimidine"
  but the declared SMILES `Clc1cnc(Cl)nc1` is the 2,5-isomer (ring analysis + Inkling naming the
  reagent "2,5-dichloropyrimidine" in the condition job corroborate). All computations used the
  declared SMILES; the label mismatch is documented, not silently corrected. PubChem CID for
  2,4-dichloropyrimidine (77531) does not match the declared structure.
- **4/10 condition candidates flagged invalid (no Pd)** by the platform itself - recorded verbatim;
  the SNAr task does not need Pd, so the flag reflects a Suzuki-prior in the condition model,
  noted as a model-bias observation.
- **DoE is plan-only.** No validated public ceritinib DoE dataset exists; `doe_plan.md` transfers
  the Wall et al. design *structure* (screening -> RSM) with justified run counts and blank
  response tables. The Wall et al. worked example is a thiooxime-ester condensation - precedent
  for methodology, not for ceritinib chemistry. No response values, optima or yields are claimed.
- **Retro top-0 is a Boc-deprotection step** (a protecting-group route, not the SNAr disconnection);
  the SNAr-consistent Goldberg route ranks top-1. Route evidence for the declared disconnection is
  the top-1, not the top-0.
- **Scale-up (kg) dimension**: no tools; plan-only.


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

