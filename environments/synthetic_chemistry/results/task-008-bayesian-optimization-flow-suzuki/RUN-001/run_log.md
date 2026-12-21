# Task 008 - Bayesian Optimization Flow Suzuki: RUN-001 Run Log

- Run ID: RUN-001 | Log generated: 2026-12-21 11:35 UTC | Branch: `agent-scientist/tasks-007-011-run-2026-12-21`
- No experimental data is generated or claimed. Submission times are derived from the doc_id ObjectId prefix (approximate, UTC); job results are as recorded at poll time.

## Timeline

| When (UTC, approx) | Event | Tool | Detail |
|---|---|---|---|
| 2026-12-08 (frozen) | Four platform jobs executed by the environment authors (recorded verbatim in tasks/task-008-bayesian-optimization-flow-suzuki/README.md; preserved, not overwritten). | - | - |
| 2026-12-08 08:34 UTC | forward_reaction -> completed | Boltzmann platform | 6b17c131bb060b9fb9af4e19 | 32 predictions; top-1 Cc1ccc(-c2ccccc2C#N)cc1 exact; model score 1.0; feasibility ~1.0 |
| 2026-12-08 08:37 UTC | retrosynthesis -> completed | Boltzmann platform | 6b17c1bdc302d1fc20821936 | 49 routes per README / 25 exported trees; top-0 Suzuki (4-bromotoluene + 2-cyanophenylboronic acid, scores 0.8915, 77.35%); top-1 Negishi-labeled (model reaction_name="negishi"; 4-bromotoluene + 2-cyanophenyl iodide, 73.91%); top-2 Suzuki (4-chlorotoluene + 2-cyanophenylboronic acid, 77.28%); exact pinacol pair not in top 5 |
| 2026-12-08 09:19 UTC | condition_recommendation -> completed | Boltzmann platform | 6b17cbb64f4a80ef1c5b8652 | 10 candidates; top-1 PdCl2(PPh3)2 / Na2CO3 / dioxane / 80-90 C; score 0.718; predicted yield 55.47%; feasibility 0.84 |
| 2026-12-08 08:51 UTC | impurity_prediction -> completed | Boltzmann platform | 6b17c50d8d17abb723d7cbb0 | 7 candidates; top-1 normal reaction; dimer + over-reaction feasibility 0.39-0.68 |
| 2026-12-21 | Environment setup: branch `agent-scientist/tasks-007-011-run-2026-12-21` created from Rebolt@98eeafe959ad; RDKit 2026.09.3 installed; `scripts/agent_scientist_validate.py` written and run (structure_validation.json); PubChem PUG REST identity checks where disputed. | None | - | - |

## Reproducibility recipes

- Re-poll any job: `boltzmann_status(doc_id=<id>, job_name=<job_type>)` (doc_ids above are stable).
- Re-download retrosynthesis artifacts: re-poll for a freshly signed GCS URL (X-Goog-Expires=300), copy the `download_url` verbatim, then `boltzmann_download(doc_id, download_url)`. Forward/condition/impurity jobs expose no download_url; their recorded fields are the sanitized top-level results.
- Re-run validation: `python environments/synthetic_chemistry/scripts/agent_scientist_validate.py` (deterministic; 14 structures across tasks 007-011).
- Frozen 2026-12-08 records are quoted verbatim from the task READMEs and were not modified.
