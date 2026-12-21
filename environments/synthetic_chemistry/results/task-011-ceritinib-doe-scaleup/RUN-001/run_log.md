# Task 011 - Ceritinib DoE Scale-Up (SNAr): RUN-001 Run Log

- Run ID: RUN-001 | Log generated: 2026-12-21 11:35 UTC | Branch: `agent-scientist/tasks-007-011-run-2026-12-21`
- No experimental data is generated or claimed. Submission times are derived from the doc_id ObjectId prefix (approximate, UTC); job results are as recorded at poll time.

## Timeline

| When (UTC, approx) | Event | Tool | Detail |
|---|---|---|---|
| 2026-12-21 | Environment setup: branch `agent-scientist/tasks-007-011-run-2026-12-21` created from Rebolt@98eeafe959ad; RDKit 2026.09.3 installed; `scripts/agent_scientist_validate.py` written and run (structure_validation.json); PubChem PUG REST identity checks where disputed. | None | - | - |
| 2026-12-21 10:32 UTC | RERUN-001 submission: retrosynthesis -> completed | boltzmann_submit (payload: SMILES only) | 6b29003b5c4dde010aadbf50 | 37 route trees; top-0 Boc-deprotection route (scores 0.4455, 66.33%, cost 211); top-1 Goldberg coupling (sulfonylanilino-dichloropyrimidine + second aniline, scores 0.5545, 44.06%, cost 19); top-2 Alloc-carbamate route (63.72%, cost 242) |
| 2026-12-21 10:32 UTC | RERUN-001 submission: forward_reaction -> completed | boltzmann_submit (payload: SMILES only) | 6b29003ffaa59badf9a9b8ca | 30 predictions; top-1 C2 mono-SNAr adduct CC(C)S(=O)(=O)c1ccccc1Nc1ncc(Cl)cn1 EXACT |
| 2026-12-21 10:32 UTC | RERUN-001 submission: condition_recommendation -> completed | boltzmann_submit (payload: SMILES only) | 6b290054866179278596d189 | top-1 Cs2CO3 / dioxane / 20-30 C; predicted yield 30.99%; feasibility 0.80; 4/10 candidates flagged invalid (no Pd) - recorded verbatim; reagent named "2,5-dichloropyrimidine" (matches the SMILES, not the README label) |
| 2026-12-21 10:32 UTC | RERUN-001 submission: impurity_prediction -> completed | boltzmann_submit (payload: SMILES only) | 6b2900585c4dde010aadbf66 | 5 candidates |

## Reproducibility recipes

- Re-poll any job: `boltzmann_status(doc_id=<id>, job_name=<job_type>)` (doc_ids above are stable).
- Re-download retrosynthesis artifacts: re-poll for a freshly signed GCS URL (X-Goog-Expires=300), copy the `download_url` verbatim, then `boltzmann_download(doc_id, download_url)`. Forward/condition/impurity jobs expose no download_url; their recorded fields are the sanitized top-level results.
- Re-run validation: `python environments/synthetic_chemistry/scripts/agent_scientist_validate.py` (deterministic; 14 structures across tasks 007-011).
- Frozen 2026-12-08 records are quoted verbatim from the task READMEs and were not modified.
