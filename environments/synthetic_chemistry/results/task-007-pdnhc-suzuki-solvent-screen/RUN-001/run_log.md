# Task 007 - Pd/NHC Suzuki Solvent Screen: RUN-001 Run Log

- Run ID: RUN-001 | Log generated: 2026-12-21 11:35 UTC | Branch: `agent-scientist/tasks-007-011-run-2026-12-21`
- No experimental data is generated or claimed. Submission times are derived from the doc_id ObjectId prefix (approximate, UTC); job results are as recorded at poll time.

## Timeline

| When (UTC, approx) | Event | Tool | Detail |
|---|---|---|---|
| 2026-12-08 (frozen) | Four platform jobs executed by the environment authors (recorded verbatim in tasks/task-007-pdnhc-suzuki-solvent-screen/README.md; preserved, not overwritten). | - | - |
| 2026-12-08 08:12 UTC | forward_reaction -> completed | Boltzmann platform | 6b17bbe4041873deb9fa39eb | 29 predictions; top-1 Cc1ccc(-c2ccccc2)cc1 exact; model score 1.0; feasibility 0.9937 |
| 2026-12-08 08:14 UTC | retrosynthesis -> completed | Boltzmann platform | 6b17bc72e3ec92d9de0fe08a | 45 routes; top-0 Suzuki (4-bromotoluene + phenylboronic acid) 78.01%; supplied pair not in top 5 |
| 2026-12-08 08:29 UTC | condition_recommendation -> FAILED | Boltzmann platform | 6b17bfd28d17abb723d7cb5b | Inkling (ChemDFM-v2) fabricated solvent quantities; ChemDFM-v2 fallback impossible (no CUDA GPU); safe_to_retry=false |
| 2026-12-08 08:32 UTC | impurity_prediction -> completed | Boltzmann platform | 6b17c0808d17abb723d7cb69 | 21 candidates; top-1 normal reaction (score 1.0); dimer + solvent-adduct candidates |
| 2026-12-21 | Environment setup: branch `agent-scientist/tasks-007-011-run-2026-12-21` created from Rebolt@98eeafe959ad; RDKit 2026.09.3 installed; `scripts/agent_scientist_validate.py` written and run (structure_validation.json); PubChem PUG REST identity checks where disputed. | None | - | - |
| 2026-12-21 10:24 UTC | RERUN-001 submission: retrosynthesis -> completed | boltzmann_submit (payload: SMILES only) | 6b28fe4d316258ab12f54056 | 53 route trees; top-0 bromobenzene + p-tolylboronic acid (scores 0.99989, step/path yield 75.73%, cost 17.0); top-1 4-bromotoluene + phenylboronic acid (= frozen top-0 pair, 77.39%); polarity flip vs frozen run |
| 2026-12-21 10:24 UTC | RERUN-001 submission: forward_reaction -> completed | boltzmann_submit (payload: SMILES only) | 6b28fe575c4dde010aadbe7b | 28 predictions; top-1 Cc1ccc(-c2ccccc2)cc1 exact; model score 1; feasibility 0.9937 |
| 2026-12-21 10:24 UTC | RERUN-001 submission: condition_recommendation -> FAILED | boltzmann_submit (payload: SMILES only) | 6b28fe5c866179278596d115 | Inkling request timed out; ChemDFM-v2 unavailable (no CUDA GPU); safe_to_retry=false - reproduced, documented as platform limitation |
| 2026-12-21 10:24 UTC | RERUN-001 submission: impurity_prediction -> completed | boltzmann_submit (payload: SMILES only) | 6b28fe61cea5714961a216d2 | 21 candidates; target reaction top-1 |

## Reproducibility recipes

- Re-poll any job: `boltzmann_status(doc_id=<id>, job_name=<job_type>)` (doc_ids above are stable).
- Re-download retrosynthesis artifacts: re-poll for a freshly signed GCS URL (X-Goog-Expires=300), copy the `download_url` verbatim, then `boltzmann_download(doc_id, download_url)`. Forward/condition/impurity jobs expose no download_url; their recorded fields are the sanitized top-level results.
- Re-run validation: `python environments/synthetic_chemistry/scripts/agent_scientist_validate.py` (deterministic; 14 structures across tasks 007-011).
- Frozen 2026-12-08 records are quoted verbatim from the task READMEs and were not modified.
