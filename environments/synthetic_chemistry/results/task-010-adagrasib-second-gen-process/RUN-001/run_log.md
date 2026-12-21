# Task 010 - Adagrasib Second-Generation Process: RUN-001 Run Log

- Run ID: RUN-001 | Log generated: 2026-12-21 11:35 UTC | Branch: `agent-scientist/tasks-007-011-run-2026-12-21`
- No experimental data is generated or claimed. Submission times are derived from the doc_id ObjectId prefix (approximate, UTC); job results are as recorded at poll time.

## Timeline

| When (UTC, approx) | Event | Tool | Detail |
|---|---|---|---|
| 2026-12-21 | Environment setup: branch `agent-scientist/tasks-007-011-run-2026-12-21` created from Rebolt@98eeafe959ad; RDKit 2026.09.3 installed; `scripts/agent_scientist_validate.py` written and run (structure_validation.json); PubChem PUG REST identity checks where disputed. | None | - | - |
| 2026-12-21 10:32 UTC | RERUN-001 submission: retrosynthesis -> completed | boltzmann_submit (payload: SMILES only) | 6b290032316258ab12f540e0 | 10 route trees; top-0 amide disconnection -> C=C(F)C(=O)O + aminopiperazine fragment (step 43.12%, path 58.94%, cost 143.11); top-1 acid chloride C=C(F)C(=O)Cl (cost 400.11); top-2 pre-acylated piperazine FGI route (cost 311.0) |
| 2026-12-21 10:32 UTC | RERUN-001 submission: forward_reaction -> completed | boltzmann_submit (payload: SMILES only) | 6b290037faa59badf9a9b8c2 | 29 predictions; top-1 adagrasib EXACT; model score 0.9999963 |
| 2026-12-21 10:32 UTC | RERUN-001 submission: condition_recommendation -> completed | boltzmann_submit (payload: SMILES only) | 6b29004a30fb54a41b508aaa | 10 candidates, ALL T3P-based; top-1 T3P / Et3N water / EtOAc / 0-10 C; predicted yield 47.94%; feasibility 0.82 |
| 2026-12-21 10:32 UTC | RERUN-001 submission: impurity_prediction -> completed | boltzmann_submit (payload: SMILES only) | 6b29004ffaa59badf9a9b8d4 | 22 candidates; classes recorded at poll time: nitrile hydrolysis, warhead dimer/oligomer, Michael-adduct species, ammonium/Mg salts |

## Reproducibility recipes

- Re-poll any job: `boltzmann_status(doc_id=<id>, job_name=<job_type>)` (doc_ids above are stable).
- Re-download retrosynthesis artifacts: re-poll for a freshly signed GCS URL (X-Goog-Expires=300), copy the `download_url` verbatim, then `boltzmann_download(doc_id, download_url)`. Forward/condition/impurity jobs expose no download_url; their recorded fields are the sanitized top-level results.
- Re-run validation: `python environments/synthetic_chemistry/scripts/agent_scientist_validate.py` (deterministic; 14 structures across tasks 007-011).
- Frozen 2026-12-08 records are quoted verbatim from the task READMEs and were not modified.
