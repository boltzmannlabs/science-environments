# PR 227 — artifact filename review

The mandatory [contribution rule](../../CONTRIBUTING.md#mandatory-file-and-artifact-naming-rules) orders generated filenames as artifact ID, tool, UTC timestamp, run reference, model identifier and parameters, followed by the original extension. Every component must come from verified execution metadata. A fallback needs environment-maintainer agreement.

## Proposed historical-publication exception

Retain the existing descriptive names for the Task 04–06 files listed individually in [artifact_naming_audit.json](artifact_naming_audit.json). Each entry maps the original repository path to the stored path, records available naming metadata and preserves a baseline SHA-256. No silent renames are proposed. JSON/CSV scientific output bytes remain unchanged. This bounded exception does not apply to future generated outputs or change the mandatory convention.

**Approval: pending environment-maintainer agreement.** No approver, approval date or approval reference is currently available. This audit is a reviewable exception request, not an approved exception or a claim of full naming compliance. Once agreement is received, record its reference and approver in the audit before treating the fallback as approved.

## Verified metadata and gaps

- Tasks 04–06 retain service job/document IDs in their `task_record.json` provenance inventories. These are not verified artifact IDs or full run IDs.
- Task 05's condition output retains experiment label `Condition Recommendation - 20261124-163541Z - deb04e`. The label supplies timestamp `20261124T163541Z` and short reference `deb04e`, but no full run ID, artifact ID, exact checkpoint identity or complete parameter manifest.
- Task 06's condition retry retains label `Condition Recommendation - 20261126-060135Z - e2ae68`, supplying timestamp `20261126T060135Z` and short reference `e2ae68` with the same missing fields. Its failed first attempt has a distinct document ID. An aggregate containing both attempts cannot be attributed solely to the retry.
- Task 04's campaign ID `a19bfc948594490f9e8f992db4f77af7` and Task 05's campaign ID `cc551cb41f4143d883437224126702c4` identify saved design campaigns, not individual execution runs. Task 06's `SC03` is a historical task alias, not a run ID.
- BayBE v1, ReactionT5, Parrot and RDKit labels describe retained tools/families/versions to the extent stated in the sources. They do not establish an exact checkpoint or complete execution environment.
- Reports and benchmark summaries combine multiple sources; there is no verified single generating tool/model/run for these aggregates. Original tool-generated filenames and original artifact IDs are unavailable. The audit retains repository names without presenting them as tool names.

No file has the complete verified metadata needed for the prescribed six-component generated name. Filling gaps with `unknown`, a newly invented ID, a timestamp decoded from a document ID, a Git date, or a guessed checkpoint would not resolve that limitation. Recover original manifests and add a reviewed migration mapping if those sources later become available.

## Validation

`python environments/synthetic_chemistry/scripts/validate_publication.py` checks mapped paths, safe path components, case collisions, retained scientific hashes, JSON/CSV syntax, Task 04–06 record links and available job associations, Task 06 saved counts, and local Markdown links in PR scope. It reports filename approval separately from technical checks. Technical success does not approve the exception or establish scientific validity. Actual results are recorded in the [Task 06 validation receipt](results/task-06-green-solvent-suzuki-optimization/validation_receipt.md).
