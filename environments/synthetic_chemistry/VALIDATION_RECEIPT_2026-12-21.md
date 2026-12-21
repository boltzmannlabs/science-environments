# Validation Receipt - Agent Scientist RUN-001 (tasks 007-011, 2026-12-21)

Per TASK_STRUCTURE.md "Validation" section. Generated 2026-12-21 11:35 UTC; base commit 98eeafe959ad6e4698387830ccf11b75dd283313.

## Tests (existing environment suite)

- `test_results`: OK | `test_task02`: OK | `test_task03`: OK
- `test_comparisons`: 2 failures - BOTH pre-existing, in `tasks/task-036-.../README.md`
  (broken link "CCCC"; loose file "paper-screening.md"). Task 036 is outside this campaign.
- `test_workspace`: 45 failures - ALL pre-existing link-checker false positives on SMILES
  fragments ("CCCC", "F", "O", "=O") in tasks/036, 065, 053, 030 READMEs. Zero failures involve
  any task-007..011, RUN-001, benchmarks or config file.
- Campaign changes are 100% additive: `git status --porcelain` shows 13 untracked artifact entries
  (plus this receipt = 14) and ZERO modified tracked files, so every failure above is
  pre-existing by construction.

## Link and JSON consistency

- 57 campaign markdown files: 0 broken relative links.
- 78 campaign JSON files: all parse cleanly (json.load).
- `git diff --check`: clean.

## Secrets / privacy scan

- grep over all campaign artifacts for signed-URL markers, cloud-bucket names, home-directory
  paths and profile paths: NO matches. No credentials, tokens or signed URLs committed.

## No-overwrite confirmation

- Frozen 2026-12-08 records: untouched (quoted in task READMEs; tasks/ directory unmodified).
- All new material under `results/task-007..011/RUN-001/`, new `benchmarks/task-007..011/`,
  `config/agent_scientist_run_2026-12-21.json`, `scripts/agent_scientist_validate.py`,
  `AGENT_SCIENTIST_REPORT_2026-12-21.md`, and this receipt - on branch
  `agent-scientist/tasks-007-011-run-2026-12-21`.

## Data-integrity notes carried into artifacts

- Task 009 input-spec bug (declared "morpholine" SMILES is oxane): documented; corrected re-run
  doc_id 6b290b20316258ab12f543d4 (exact top-1) recorded alongside the frozen mismatch.
- Task 011 isomer mislabel ("2,4-" declared SMILES is the 2,5-isomer): documented; computations
  used declared SMILES.
- No experimental data is generated or claimed; model- vs literature-reported values strictly
  separated everywhere.
