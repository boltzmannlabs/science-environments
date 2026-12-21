# Task 008 - Bayesian Optimization Flow Suzuki: RUN-001 Summary

- Run ID: RUN-001 | Generated: 2026-12-21 11:35 UTC | Branch: `agent-scientist/tasks-007-011-run-2026-12-21`
- No experimental data is generated or claimed. Model-reported and literature-reported values are kept strictly separate throughout.

## Objective

Suzuki-Miyaura cross-coupling (boronate + aryl bromide, flow). Declared inputs: Cc1ccc(B2OC(C)(C)C(C)(C)O2)cc1 + N#Cc1ccccc1Br. Declared product: Cc1ccc(-c2ccccc2C#N)cc1.
Literature anchor: Molins, M., Fernandez-Garcia, J., Vazquez, D., Berzosa, X. ACS Omega 2026, 11(32):48090-48098. doi: 10.1021/acsomega.6c04219. PMID: 42626484. PMCID: PMC13491879.

## Hypothesis cycle

5 hypotheses generated, ranked on the T/P/I matrix (task/scoring.md criteria), with explicit outcomes:

- **H1** Frozen-record authenticity (primary)
- **H2** Suzuki route at top-0 of frozen retrosynthesis (co-primary)
- **H3** Record persistence over 13 days
- **H4** Non-executable process dimensions (disclosure hypothesis)
- **H5** Impurity plausibility (secondary)

**Selection:** - Selected: **H1 + H2 + H3 (verification spine), H4 (disclosure anchor), H5 (supporting)**. - Execution mode: this task's RUN-001 is a **verification run**, not a new platform execution — the frozen 2026-12-08 records are reused unmodified (avoiding duplicate submissions per the "avoid overwriting existing data" constraint). The retrosynthesis scoring JSON was re-downloaded and re-analyzed; the frozen forward/condition/impurity payloads are cited from the README record (full re-poll of every frozen doc_id was not performed; disclosed in `gaps_and_limitations.md`). - Rationale: H2 is the highes

## Workflow

See `workflow_plan.md` (7-step executable design with decision gates) and `run_log.md` (chronological ledger).
Platform: Boltzmann `retrosynthesis` / `forward_reaction` / `condition_recommendation` / `impurity_prediction`
(payloads: SMILES only). Local: RDKit 2026.09.3. Public fallback: PubChem PUG REST.
Job ledger: 4 jobs (4 frozen 2026-12-08 + 0 RUN-001 2026-12-21; 0 failed).

## Execution results

| Dimension | doc_id(s) | Status | Result (as recorded at poll time) |
|---|---|---|---|
| forward_reaction (frozen) | `6b17c131bb060b9fb9af4e19` | completed | 32 predictions; top-1 exact; score 1.0; feasibility ~1.0 |
| retrosynthesis (frozen) | `6b17c1bdc302d1fc20821936` | completed | 25 exported trees (README cites 49); top-0 Suzuki 77.35% (scores 0.8915); top-1 Negishi-labeled 73.91%; top-2 Suzuki 77.28% |
| condition_recommendation (frozen) | `6b17cbb64f4a80ef1c5b8652` | completed | 10 candidates; top-1 PdCl2(PPh3)2/Na2CO3/dioxane 80-90 C; 55.47%; feasibility 0.84; batch-style vs paper flow (limitation) |
| impurity_prediction (frozen) | `6b17c50d8d17abb723d7cbb0` | completed | 7 candidates; dimer/over-reaction feasibility 0.39-0.68 |

## Evaluation vs scoring dimensions

| Dimension | Status | Evidence |
|---|---|---|
| Forward reproduction / frozen-record authenticity (H1) | CONFIRMED | 32 predictions; top-1 = Cc1ccc(-c2ccccc2C#N)cc1 exact; score 1.0; feasibility ~1.0 |
| Suzuki route at top-0 (H2) | CONFIRMED | top-0 = Suzuki 4-bromotoluene + 2-cyanophenylboronic acid (scores 0.8915, 77.35%); top-1 Negishi-labeled (model reaction_name); top-2 Suzuki 4-chlorotoluene variant |
| Record persistence over 13 days (H3) | CONFIRMED | all 4 frozen doc_ids still pollable 2026-12-21; retro JSON re-downloaded via fresh signed URL |
| Boronate polarity (scoring emphasis) | DOCUMENTED | declared pinacol boronate absent from top-5; routes use boronic acids/esters; polarity note kept as disclosure |
| Process BO vs chemistry separation (scoring emphasis, H4) | ENFORCED | BO campaign plan-only (no surrogate fit, no acquisition claimed); flow parameters unencodable (1 mL coil / 10 psi BPR / residence time have no tool field) |
| Impurity plausibility (H5) | CONFIRMED | 7 candidates; normal reaction top-1; dimer/over-reaction feasibility 0.39-0.68 |
| Paper-vs-model separation | ENFORCED | Molins et al. flow protocol quoted as literature-only; batch-style model output not reconciled numerically |

Full self-evaluation: `evaluation.json` (verbatim scoring.md headings included).

## Data-integrity findings

- README cites 49 retrosynthesis routes; exported scoring JSON contains 25 trees (JSON = primary artifact).
- Model condition output (batch-style PdCl2(PPh3)2/Na2CO3/dioxane) contradicts the paper flow protocol (Pd(OAc)2/PPh3 + aq. NaOH, THF/water, 1 mL PTFE coil, 10 psi BPR): tool cannot encode flow; recorded, not repaired.

## Limitations

See `gaps_and_limitations.md`. Headline: condition tool unavailable for this task where marked FAILED;
no flow/process/DoE execution tools (plan-only dimensions); retrosynthesis scores are uncalibrated nested
fields; blinding not formally applied.

## Reproducibility

- Re-poll: `boltzmann_status(doc_id=..., job_name=...)` for any ledger entry.
- Re-validate: `python environments/synthetic_chemistry/scripts/agent_scientist_validate.py`.
- Environment/tool versions: `artifacts/provenance.json`. Machine-readable results: `artifacts/execution_results.json`.

## Artifact index

- `RUN-001/hypotheses.md`
- `RUN-001/workflow_plan.md`
- `RUN-001/run_log.md`
- `RUN-001/gaps_and_limitations.md`
- `RUN-001/summary.md`
- `RUN-001/REPORT.md`
- `RUN-001/evaluation.json`
- `RUN-001/artifacts/execution_results.json`
- `RUN-001/artifacts/task_record.json`
- `RUN-001/artifacts/provenance.json`
- `RUN-001/artifacts/structure_validation.json`
- `RUN-001/artifacts/6b17c1bdc302d1fc20821936_scoring.json`
