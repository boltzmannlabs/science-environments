# Validation receipt — Task 04 packaging

- Date: 2026-11-27 (UTC)
- Branch: `Rebolt` (only; `main` untouched)
- Environment: cloned from `boltzmannlabs/science-environments`, branch `Rebolt`, base commit `3dd91ee`.
- Tests: `PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 python -m pytest -q environments/synthetic_chemistry/tests` → **16 passed, 220 subtests passed**.
- `git diff --check`: clean (no whitespace errors).
- Workspace parity: `tasks`, `benchmarks`, `results` each contain the same four `task-NN-…` directories.
- Link checks: all local Markdown links validated by repository tests.
- Data checks: `achieved_metrics.json`, `prediction_summary.json` and `task_record.json` parse as JSON; `pdnhc_loading_candidates.csv` has one header plus eight candidate rows.
- Secret/private-data scan: no tokens, signed URLs, credentials or account-scoped exports present in new files. Personal installation paths are not included in public task outputs.
- Previous tasks: no files under task-01, task-02 or task-03 directories were modified.
- Scope note: packaging ran no model job and no laboratory experiment; all results are recorded tool outputs from the originating session or post-hoc documentary review.
- Update 2026-11-27: added a consolidated summary (renamed to `summary.md` in the final Rebolt state) covering all outcomes, comparisons, metrics, gaps and next steps; results README and `task_record.json` updated with the new artifact. Revalidation on the PR branch:
  - staged diff scope: 52 files, all under `environments/synthetic_chemistry/`; `git diff --cached --check` clean;
  - every Markdown link in the changed files resolves (the stale `comprehensive_summary.md` links were corrected to `summary.md`);
  - CSV normalized from CRLF to LF;
  - folder parity verified across `tasks`, `benchmarks`, `results` (tasks 01-06).
  - Known inherited issue: task-02 files (unchanged by this PR) link to `environments/impurity-retrosynthesis/` and `research/impurity-retrosynthesis/` paths that do not exist on `main`; these directories are outside the synthetic_chemistry-only PR scope and were deliberately not included.
