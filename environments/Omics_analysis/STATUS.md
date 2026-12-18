# Omics status

Updated: 2026-12-09. Status: **historical evidence organized; scientific revalidation pending**.

## Completed in this migration

- Applied the identifier convention to Task 1 as a pilot: `TASK-001-pbmc3k-qc-filtering`, `CFG-TASK-001`, `RUN-20261101-001`, `RESULT-RUN-20261101-001`, and `BM-001`; previous paths and identifiers are mapped in `migration_map.json`.
- Indexed all 10 task definitions and created 15 task-linked execution/result packages.
- Standardized descriptive task-folder slugs to lowercase kebab-case across task, run, result, analysis-script, and benchmark paths; recorded prior folder names in `migration_map.json`.
- Moved benchmark evaluator code into `benchmark/evaluation/` and updated its indexes, guides, and run/result path references. Analysis scripts remain under `scripts/analysis/`.
- Documented why no environment-local configuration snapshots or optional `src/` and `docs/decisions/` directories are present. Archive and scorer contract tests are kept under `tests/`.
- Preserved task definitions, scientific data outputs and benchmark scores; local-path text in selected provenance records, reports, scripts, and logs is sanitized and its source/current checksums are recorded.
- Recovered missing manifests for tasks 01–04, task 04 assignments/processed data, task 01 filtered data, task 02 input/processed data, and task 03 prepared input.
- Preserved original and differing source reports separately, including the complete task 01 report.
- Recovered analysis scripts and input references where available. For Task 05 and Task 06 Run 2, the user confirmed that the same input files were provided as for Run 1; manifests link to the Run 1 archive snapshots, while the actual Run 2 input directories are unknown. Their Run 2 analysis scripts remain unavailable. Added Task 07 `RUN-20261118-002` and Task 08 `RUN-20261116-002` after the user confirmed DiscoveryRSI identity. The date component of each run ID comes from its task prompt timestamp; actual start/end times remain unknown.
- Recovered task 09 QC/plots and tasks 09–10 execution logs; retained task 10's first-attempt error log.
- Recorded configuration identifiers and checksums where available, with explicit source manifests, run/result identities and integrity validation.
- Removed machine-specific absolute paths from the 59 affected repository files, now itemised under `path_sanitization.changed_files` in `migration_map.json`. Provenance uses portable `profile://` and `runtime://` references; recovered scripts use environment variables or relative path defaults where fixed local paths were present. Source `.sci` profiles were not changed.
- Added explicit old-to-new path and checksum records for the 12 Task 07/08 Run 2 artifacts moved into their run result packages; sanitized report copies retain both source and current checksums in `migration_map.json`.
- Repaired mislabeled PBMC grader modules while preserving original code. Report-dependent rubrics remain unscored; task 01's QC-only rubric is unaffected.

Review follow-up on 2026-12-09:

- Restored the read-only archive validator [validate_structure.py](scripts/validate_structure.py) and the migration's 41 tests under `tests/`, adapted to the layout in use since 2026-12-03 and extended to 74 tests.
- Corrected 18 per-run checksums that still held the pre-sanitization value: `sha256` now matches the published file and `original_sha256` keeps the earlier value, as `migration_map.json` already did.
- Corrected the limitation sentences that described those 18 files as unchanged.
- Gave the two Task 07/08 Run 2 provenance files the field names the other thirteen packages use (`path`, `config_sha256`, `run_path`); no value changed.
- Relabelled two `migration_map.json` entries that called a modified copy an original file.
- Replaced four byte-identical duplicate inputs under Task 04 (68 MB) with checksum references to the Task 01 copies, and reviewed the added datasets against storage limits; see [MIGRATION.md](MIGRATION.md#large-datasets-and-storage).

## Still needed

| Item | Current state | Next action |
|---|---|---|
| Task 05 and Task 06 Run 2 inputs/scripts | Same input files as Run 1 were provided (user-confirmed); manifests link to archived Run 1 snapshots, but Run 2 input directories are unknown; Run 2 scripts remain unavailable | Recover Run 2 scripts and execution input paths if available; do not treat Run 1 scripts as substitutes |
| Agent identity for tasks 09–10 | GPT-6-sol (user-confirmed) | Recorded in both run records and result reports |
| Historical start/end dates and code revision | Unknown | Recover original execution records if available |
| Original resolved settings | Partially recoverable from saved manifests/summaries/code | Review reconstructions before a reproducibility claim |
| PBMC report-section grading | Original report grader implementation unavailable; Task 04 matched re-scores cover five sections (0.90 weight) for both runs | Recover the original report grader before producing full comparable Task 04 scores; preserve the original Run 1 full score separately |
| Full artifact filename convention | Historical artifacts retain their recorded names and provenance | Apply the mandatory component format to new generated artifacts; review legacy names if requested |
| Historical benchmark hashes | Preserved claims; not an independent certificate | Review against current bytes before trusting old evaluations |
| Repository storage policy and Git LFS | No written policy and no LFS in use; this change adds about 460 MB and no file above 100 MB | Maintainer decision on a repository-wide policy; candidate files are listed in MIGRATION.md |
| Reachable migration base commit | `4b4e55b3` is on this pull request's branch, not on `main` | Keep the branch or tag the commit so pre-migration checksums stay verifiable |
| Scientific evaluation and complete reruns | Not performed in this migration | Review methods, then run in isolated workspaces as needed |

## Validation

Four different things are reported separately below. Only the first can be reproduced from a checkout with the commands given.

### Archive integrity (reproducible)

From the repository root:

```bash
python3 -B environments/Omics_analysis/scripts/validate_structure.py --json
python3 -B -m pytest environments/Omics_analysis/tests -q -p no:cacheprovider
```

The validator is read-only and needs only the Python standard library. Result on 2026-12-09: **0 errors, 32 warnings** over 10 tasks, 15 run records, 15 result packages, 117 artifacts, 58 input entries, 36 scripts, 97 JSON files, 64 Python files and 211 local links. The warnings are the two Task 05 and Task 06 Run 2 script manifests with no preserved scripts, and 30 mapped source paths that exist in no commit because tasks 09 and 10 were first added by this change.

Source checksums: 122 of the 152 mapped files were compared with `base_commit` and all match. That commit is on this pull request's branch, so run `git fetch origin saneeya/omic` first; without it the validator reports that the comparison was skipped.

Tests on 2026-12-09: **74 passed**, 64 validator contract tests and 10 scorer contract tests. The scorer tests need numpy and pandas and are skipped when either is missing. They use temporary synthetic fixtures, do not read the archived outputs, and rerun or rescore nothing.

Run on the records before the corrections above, the same validator reported **51 errors**: the 18 stale checksums, the two provenance files with different field names and the two mislabelled map entries.

What these checks establish is file organization, identities, paths and checksums. They do not show that any analysis is correct or reproducible.

### Earlier migration checks (historical)

These were reported when they were run, with one-off commands against working trees that have since changed. They are kept as history, not as reproducible evidence.

- 2026-11-28: **41 archive/scorer tests passed**, the 31 validator and 10 scorer contract tests, since restored under `tests/` and extended. Structural validation then reported 15 runs/results, 115 artifacts, 47 input entries and 34 scripts, with eight expected warnings for the then-unavailable second-run input and script sets; 154 original files and 108 recovered source files were reported as checksum-matched. The migration map now lists 152 mapped files and 120 recovered files, and current counts come from the validator.
- 2026-12-03: Task 07/08 Run 2 identifiers, checksums and JSON were checked; 15 run/result pairs, 196 Markdown links, 97 JSON files and 29 evaluator relocation records were verified; the Task 07/08 Run 2 benchmark JSONs were restored byte-for-byte.
- 2026-12-04: path sanitation; 97 JSON files parsed and 61 Python files passed syntax parsing. Eight ignored compiled Python cache files were removed because they embedded absolute source paths; `.gitignore` excludes regenerated caches.

`git diff --check` passed on those dates because the new files were untracked at the time. Over the whole change it reports trailing whitespace in eight files: preserved evidence under `runs/` and `results/`, one recovered script, and four task definitions that carry legacy wording. Those bytes are kept as recorded.

### Evaluator re-execution (not archive validation)

The two Task 04 `benchmark_result.json` files are re-scores produced on 2026-12-03 by executing the repaired PBMC scorer on both runs' preserved outputs. Five sections were scored and the Run 1 section values reproduce the saved ones; the report section was not scored because its grader is unavailable, so the re-scores cover 0.90 of the rubric weight. The evaluator entry point, source checksums, package versions and the override are recorded inside each file. This was an evaluator run on historical outputs, not an archive check and not a rerun of the analyses.

### Scientific revalidation

**Not performed.** No analysis script was rerun, no other saved score was recomputed, and the structural checks above are not evidence of scientific reproducibility. Saved scores are historical claims; see the table under "Still needed".

No dependency installation or scientific analysis execution was performed for the record updates or the 2026-12-09 follow-up.
