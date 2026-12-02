# Task 06 — validation receipt

Validation performed on 2026-12-02 (UTC), using Python 3.12.7, for PR #227 on branch `pr/synthetic-chemistry-rebolt-to-main`. Pre-correction head: `b9bf5e7553b392ada84e54a903e643879608c73d`.

This is a publication validation event. It is not the date or run identity of the historical scientific executions. Their unavailable metadata is documented in [task_record.json](task_record.json).

## Commands and actual outcomes

All commands run from the repository root:

```sh
python -m unittest discover -s environments/synthetic_chemistry/tests -p 'test_*.py' -v
```

Executed before corrections and again after corrections. Both runs reported `Ran 16 tests` and `FAILED (failures=3, errors=1)`. The failures/errors are inherited Task 02 dependency problems:

- `test_comparisons.TestComparisons.test_local_links`: missing `research/impurity-retrosynthesis/references.md`.
- `test_workspace.TestWorkspace.test_all_environment_markdown_local_links`: two failing subtests, for that reference file and `environments/impurity-retrosynthesis/config/targets.json`.
- `test_workspace.TestWorkspace.test_documented_target_structures_match_source_records`: `FileNotFoundError` for that configuration file.

Those external dependencies and Task 01–03 records were left unchanged. Historical Task 04/05 receipts describe their own earlier environments; their success claims are not evidence that this checkout passes the full suite.

```sh
python environments/synthetic_chemistry/scripts/validate_publication.py
```

Outcome: **PASS** — 48 filename mappings; unchanged scientific JSON/CSV hashes; 15 JSON files parsed; 5 CSV files checked; 225 local Markdown links resolved; Task 04–06 record links, folder parity and saved job IDs checked. Task 06 indexes, 17 saved structure records, 480-candidate campaign, 12 unique condition rows, products and impurity job associations agree. A scoped pattern scan found no personal paths, signed-URL credentials or recognized token/private-key patterns. One personal installation path found in the Task 04 benchmark documentation was removed before the passing scan. This command checks all Task 04–06 mapped files and the updated indexes, not only Task 06. It compares saved scientific artifact bytes to pre-correction hashes; it does not regenerate outputs. Stored structure-validity flags and count consistency are checked without rerunning RDKit. Original optimizer files listed in `optimizer_campaigns.json` are unavailable and are not treated as packaged artifacts.

```sh
git diff --check
git diff --cached --check
```

Outcome: **PASS** — no whitespace errors in the working or staged diff.

## Naming and provenance limits

The [filename audit](../../ARTIFACT_NAMING.md) and [machine-readable mapping](../../artifact_naming_audit.json) document missing generated-name components and the proposed retained-name fallback. Technical path checks do not establish six-component naming compliance. Maintainer agreement remains pending unless an explicit approval reference is recorded in the audit.

No historical full run IDs, original artifact IDs, missing execution timestamps, exact model checkpoints or configuration hashes were reconstructed. Saved service job IDs, campaign IDs, local labels and the two available experiment-label timestamps are preserved with their distinct meanings in the task records.

## Checks not performed

No model/service jobs, local optimizer campaigns, RDKit recalculation, model training or laboratory experiments were run for this correction. Original execution replay is blocked by unavailable manifests, checkpoints, input/configuration hashes and raw outputs. No independent experimental validation, solvent ranking, yield accuracy or scientific improvement is established. External paper links and literature claims were not revalidated during this documentation change.
