# Task 009 - SAC Buchwald-Hartwig Amination: RUN-001 Run Log

- Run ID: RUN-001 | Log generated: 2026-12-21 11:35 UTC | Branch: `agent-scientist/tasks-007-011-run-2026-12-21`
- No experimental data is generated or claimed. Submission times are derived from the doc_id ObjectId prefix (approximate, UTC); job results are as recorded at poll time.

## Timeline

| When (UTC, approx) | Event | Tool | Detail |
|---|---|---|---|
| 2026-12-08 (frozen) | Four platform jobs executed by the environment authors (recorded verbatim in tasks/task-009-sac-buchwald-hartwig-amination/README.md; preserved, not overwritten). | - | - |
| 2026-12-08 09:08 UTC | forward_reaction -> completed | Boltzmann platform | 6b17c8fc041873deb9fa3aca | 32 predictions; top-1 c1ccc(C2CCOCC2)cc1 (2-phenyloxane, C-C arylation onto oxane); score 0.9983; feasibility 0.997; declared morpholine target NOT in top 2 |
| 2026-12-08 08:54 UTC | retrosynthesis -> completed | Boltzmann platform | 6b17c5aa041873deb9fa3a8d | 49 routes; top-0 Ullmann-Goldberg (bromobenzene + morpholine); no iodobenzene route in top 10 |
| 2026-12-08 09:13 UTC | condition_recommendation -> FAILED | Boltzmann platform | 6b17ca264f4a80ef1c5b8634 | Inkling request timed out; ChemDFM-v2 unavailable (no CUDA GPU) |
| 2026-12-08 09:10 UTC | impurity_prediction -> completed | Boltzmann platform | 6b17c989e3ec92d9de0fe15b | 16 candidates; top-1 normal reaction; biaryl/over-reaction + dimer feasibility 0.4-0.7 |
| 2026-12-21 | Environment setup: branch `agent-scientist/tasks-007-011-run-2026-12-21` created from Rebolt@98eeafe959ad; RDKit 2026.09.3 installed; `scripts/agent_scientist_validate.py` written and run (structure_validation.json); PubChem PUG REST identity checks where disputed. | None | - | - |
| 2026-12-21 11:18 UTC | RERUN-001 submission: forward_reaction -> completed | boltzmann_submit (payload: SMILES only) | 6b290b20316258ab12f543d4 | CORRECTED re-run (input Ic1ccccc1.C1COCCN1, true morpholine): 15 predictions; top-1 c1ccc(N2CCOCC2)cc1 (N-phenylmorpholine) EXACT; model score 1; feasibility 0.999 |

## Reproducibility recipes

- Re-poll any job: `boltzmann_status(doc_id=<id>, job_name=<job_type>)` (doc_ids above are stable).
- Re-download retrosynthesis artifacts: re-poll for a freshly signed GCS URL (X-Goog-Expires=300), copy the `download_url` verbatim, then `boltzmann_download(doc_id, download_url)`. Forward/condition/impurity jobs expose no download_url; their recorded fields are the sanitized top-level results.
- Re-run validation: `python environments/synthetic_chemistry/scripts/agent_scientist_validate.py` (deterministic; 14 structures across tasks 007-011).
- Frozen 2026-12-08 records are quoted verbatim from the task READMEs and were not modified.
