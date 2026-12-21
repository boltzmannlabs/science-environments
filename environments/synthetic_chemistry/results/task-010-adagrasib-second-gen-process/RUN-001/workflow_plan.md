# Task 010 - Adagrasib Second-Generation Process: RUN-001 Workflow Plan

- Run ID: RUN-001 | Generated: 2026-12-21 11:35 UTC | Branch: `agent-scientist/tasks-007-011-run-2026-12-21` (base Rebolt@98eeafe959ad)
- Executor: Hermes Agent Scientist (profile task-2), GitHub account `juturisaikiran1-ai`
- No experimental data is generated or claimed; all statements are in-silico or literature-derived.

## Objective (from tasks/task-010-adagrasib-second-gen-process/README.md + scoring.md)

Reaction class: Amide coupling (fluoroacrylamide warhead formation)
Declared inputs: OC(=O)C(F)=C (2-fluoroacrylic acid, sodium salt per paper) + CN1CCCC1COc1nc2c(c(N3CCNC(CC#N)C3)n1)CCN(c1cccc3cccc(Cl)c13)C2 (aminopiperazine fragment)
Declared product: C=C(F)C(=O)N1CCN(c2nc(OCC3CCCN3C)nc3c2CCN(c2cccc4cccc(Cl)c24)C3)CC1CC#N
Literature anchor: Chen et al. Org. Lett. 2023, 25(6), 944-949 (MRTX849/adagrasib synthesis). doi: 10.1021/acs.orglett.2c04266. PMID: 36723667. PMCID: PMC9942190.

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
- Crystallization control, genotoxicity control (sulfonate/alkyl-sulfonate alert) and scale-up economics: no tool encodes these; plan-only, no fabricated numbers.
- Paper-vs-model separation (required by scoring): the tool's predicted yield (47.94%) and the paper's isolated yields (85% for adagrasib via T3P + sodium (fluoro)acrylate salt) are never numerically compared; qualitative alignment only.
- Coupling-agent screen (T3P vs carbodiimide vs uronium): the condition job returned T3P-based candidates only; a quantitative agent comparison is not possible from one job.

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
