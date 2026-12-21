# Task 011 - Ceritinib DoE Scale-Up (SNAr): RUN-001 Workflow Plan

- Run ID: RUN-001 | Generated: 2026-12-21 11:35 UTC | Branch: `agent-scientist/tasks-007-011-run-2026-12-21` (base Rebolt@98eeafe959ad)
- Executor: Hermes Agent Scientist (profile task-2), GitHub account `juturisaikiran1-ai`
- No experimental data is generated or claimed; all statements are in-silico or literature-derived.

## Objective (from tasks/task-011-ceritinib-doe-scaleup/README.md + scoring.md)

Reaction class: SNAr on dichloropyrimidine + written DoE plan
Declared inputs: Clc1cnc(Cl)nc1 (declared "2,4-dichloropyrimidine"; actually 2,5-isomer - see data-integrity findings) + CC(C)S(=O)(=O)c1ccccc1N (2-isopropylsulfonylaniline)
Declared product: CC(C)S(=O)(=O)c1ccccc1Nc1ncc(Cl)cn1 (C2 mono-SNAr adduct)
Literature anchor: Wall, Koeritz, Stanley & VanVeller. ACS Catal. 2025, 15(11), 8885-8893 (DoE methodology; verified worked example = thiooxime-ester condensation). doi: 10.1021/acscatal.5c01626. PMID: 40502975. PMCID: PMC12150262.

## Tools and parameters

- Boltzmann platform jobs (4 job types): `retrosynthesis`, `forward_reaction`,
  `condition_recommendation`, `impurity_prediction`. Submission schema: `job_name` +
  `experiment_data` (+ optional `experiment_name`). Payloads contain SMILES only.
- Local: RDKit 2026.09.3 (validation, canonical identity checks, ring analysis).
- Public-tool fallback: PubChem PUG REST (`/rest/pug/compound/name/<name>/cids/JSON`,
  `/rest/pug/compound/property/.../JSON`; User-Agent `agent-scientist/1.0`) for
  structural-identity verification where the task README's declarations are disputed.
- Retrieval policy: GCS bucket is private; artifacts fetched only via freshly signed
  URLs (X-Goog-Expires=300), copied verbatim, used immediately. Jobs without
  download_url (forward/condition/impurity) are recorded as sanitized fields with the
  doc_id + job_name re-poll recipe.
- Failure policy: `safe_to_retry: false` -> record verbatim, no retry, defer dependent
  hypotheses. No duplicate submissions of already-terminal jobs.
- DoE responses/optima: no validated public ceritinib DoE dataset exists (README source status); `doe_plan.md` is plan-only - design structure, factor ranges, run-count justification, blank response tables. The Wall et al. worked example (thiooxime-ester condensation) is precedent for design structure only.
- Isomer-label discrepancy (declared '2,4-dichloropyrimidine' SMILES is the 2,5-isomer): declared SMILES used for all computations; discrepancy documented, not silently corrected.
- Scale-up (kg) dimension: no tool; plan-only.

## Workflow (executable design)

| # | Step | Tool / parameter | Decision gate |
|---|------|------------------|---------------|
| S1 | Input structure validation | RDKit 2026.09.3 (`scripts/agent_scientist_validate.py`): parse, canonicalize, formula/MW, ring analysis; cross-check vs README-declared SMILES and PubChem PUG REST where identity is disputed | any parse failure or identity mismatch -> stop, document, do not submit |
| S2 | Hypothesis generation + ranking | this file's companion `hypotheses.md` (T/P/I matrix, max 15) | select top hypotheses; record deferrals with reason |
| S3 | Job submission | Boltzmann platform: `boltzmann_submit` with `job_name` + `experiment_data` (retrosynthesis / forward_reaction / condition_recommendation / impurity_prediction) | payload = SMILES only (no literature values); one submission per job type |
| S4 | Poll to terminal state | `boltzmann_status(doc_id, job_name)`; wait in foreground | FAILED with `safe_to_retry: false` -> record verbatim error, do not retry, defer dependent hypotheses |
| S5 | Artifact retrieval | `boltzmann_download` with freshly signed `download_url` (re-poll first; 300 s expiry; verbatim URL only) | jobs without download_url -> record sanitized top-level fields + re-poll recipe |
| S6 | Result classification | RDKit canonical-SMILES identity vs declared target; route-class inspection (reaction_name/templates); yield/score fields read as model estimates only | exact match / mismatch recorded as-is; no repair of model output |
| S7 | Evaluation + recording | compare vs `tasks/<id>/scoring.md` dimensions and literature anchor (`papers.md`); write execution_results.json, summary.md, gaps_and_limitations.md | paper-reported vs model-reported kept strictly separate |

### Non-executable dimensions (plan-only, disclosed)

## Reproducibility

- Every job is identified by doc_id (see `run_log.md` and `artifacts/execution_results.json`);
  any reader can re-poll with `boltzmann_status(doc_id=..., job_name=...)`.
- Validation script: `environments/synthetic_chemistry/scripts/agent_scientist_validate.py`
  (deterministic; outputs `RUN-001/artifacts/structure_validation.json`).
- Existing data was not overwritten: frozen 2026-12-08 records remain in the task
  READMEs; all new material lives under `RUN-001/`.
