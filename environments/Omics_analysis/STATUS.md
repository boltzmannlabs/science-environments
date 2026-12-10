# Omics status

Updated: 2026-12-04. Status: **historical evidence organized; scientific revalidation pending**.

## Completed in this migration

- Applied the identifier convention to Task 1 as a pilot: `TASK-001-pbmc3k-qc-filtering`, `CFG-TASK-001`, `RUN-20261101-001`, `RESULT-RUN-20261101-001`, and `BM-001`; previous paths and identifiers are mapped in `migration_map.json`.
- Indexed all 10 task definitions and created 15 task-linked execution/result packages.
- Standardized descriptive task-folder slugs to lowercase kebab-case across task, run, result, analysis-script, and benchmark paths; recorded prior folder names in `migration_map.json`.
- Moved benchmark evaluator code into `benchmark/evaluation/` and updated its indexes, guides, and run/result path references. Analysis scripts remain under `scripts/analysis/`.
- Documented why no environment-local configuration snapshots or optional `tests/`, `src/`, and `docs/decisions/` directories are present.
- Preserved task definitions, scientific data outputs and benchmark scores; local-path text in selected provenance records, reports, scripts, and logs is sanitized and its source/current checksums are recorded.
- Recovered missing manifests for tasks 01–04, task 04 assignments/processed data, task 01 filtered data, task 02 input/processed data, and task 03 prepared input.
- Preserved original and differing source reports separately, including the complete task 01 report.
- Recovered analysis scripts and input references where available. For Task 05 and Task 06 Run 2, the user confirmed that the same input files were provided as for Run 1; manifests link to the Run 1 archive snapshots, while the actual Run 2 input directories are unknown. Their Run 2 analysis scripts remain unavailable. Added Task 07 `RUN-20261118-002` and Task 08 `RUN-20261116-002` after the user confirmed DiscoveryRSI identity. The date component of each run ID comes from its task prompt timestamp; actual start/end times remain unknown.
- Recovered task 09 QC/plots and tasks 09–10 execution logs; retained task 10's first-attempt error log.
- Recorded configuration identifiers and checksums where available, with explicit source manifests, run/result identities and integrity validation.
- Removed machine-specific absolute paths from the 59 affected repository files. Provenance uses portable `profile://` and `runtime://` references; recovered scripts use environment variables or relative path defaults where fixed local paths were present. Source `.sci` profiles were not changed.
- Added explicit old-to-new path and checksum records for the 12 Task 07/08 Run 2 artifacts moved into their run result packages; sanitized report copies retain both source and current checksums in `migration_map.json`.
- Repaired mislabeled PBMC grader modules while preserving original code. Report-dependent rubrics remain unscored; task 01's QC-only rubric is unaffected.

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
| Scientific evaluation and complete reruns | Not performed in this migration | Review methods, then run in isolated workspaces as needed |

## Validation

Migration checks on 2026-11-28: **41 archive/scorer tests passed**. At that time, structural validation reported **15 runs/results, 115 artifacts, 47 input entries and 34 scripts**, with eight expected warnings for the two then-unavailable second-run input/script sets. All **154 original files** were found at checksum-identical mapped locations; all **108 recovered source files** matched their source and destination hashes. The two newly recovered Run 2 packages add 12 result artifacts, two script entries, and two input references; see their manifests and provenance for checksums and limitations. These additions have not been scientifically rerun or revalidated.

Current Task 07/08 Run 2 record checks on 2026-12-03: run/config/result identifiers agree; input, script, and artifact SHA-256 values match their archived or original files; JSON parsing and `git diff --check` passed. These are archive integrity checks, not scientific revalidation.

Structure update checks on 2026-12-03: all **15 run/result pairs**, **196 Markdown links**, and **97 JSON files** were checked. All local Markdown links resolve and all JSON files parse. The migration map's current paths and checksums, recovered-file paths and checksums, and **29 evaluator relocation records** were verified. The Task 07/08 Run 2 benchmark JSONs were restored byte-for-byte from their original benchmark paths and their hashes were checked. Task 04 has matched re-scores for both runs: five sections were scored, the Run 1 section values reproduce exactly, and the report section was not scored because its grader was unavailable (0.90 rubric weight scored). No analysis was rerun and no scientific revalidation was performed.

Path sanitation checks on 2026-12-04: no absolute host paths remain in text or source files under this environment; all 97 JSON files parse and all 61 Python files pass syntax parsing. Eight ignored compiled Python cache files were removed because they embedded absolute source paths; `.gitignore` excludes regenerated caches.

No dependency installation or scientific analysis execution was performed during these record updates.
