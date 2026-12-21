# Task 009 - RUN-001 Report (Agent Scientist, 2026-12-21)

**Verdict: PARTIAL** - No experimental comparison is possible in this run; task-007 additionally has a failed condition dimension in both runs; task-009 has a failed frozen condition job (forward recovered via corrected re-run).

- Hypotheses: 7 generated (H1, H2, H3, H4, H5, H6, H7); selected and executed per `hypotheses.md`.
- Platform jobs: 5 total (4 frozen reused, 1 executed this run, 1 failed with safe_to_retry=false).
- Forward product identity: frozen record mismatched (input-spec bug: declared morpholine SMILES is oxane); CORRECTED re-run exact top-1 (doc_id 6b290b20316258ab12f543d4)
- Retrosynthesis / condition / impurity: see `summary.md` result table and `artifacts/execution_results.json`.
- Literature comparison: separation enforced; reference: Giannakakis, G et al. (full citation in `summary.md`).
- All artifacts under `RUN-001/`; frozen records untouched; branch `agent-scientist/tasks-007-011-run-2026-12-21`.

Generated 2026-12-21 11:35 UTC. No experimental data is generated or claimed.
