# MAIN disposition of final independent result review (2026-11-29T12:55Z)

Source: genuinely NEW post-validation leaf review by `monoclonal-evidence-reviewer-v2`,
native leaf run ID `sa-0-dde513ce` (parent coordinator `sa-0-fb5e9697`, root
`antibody-specialist-v2` `sa-0-9e0e0139`); record
`review/result_review_monial-evidence-reviewer-v2_v1_run001_20261129T125523Z.json`
(actual filename uses `monoclonal-`), on-disk SHA-256
`5299bfa4f6f20e52926a4d313db98d62f89885cef75b8f262b49b43b4664ffbb`.
The native-recorded write hash `930e0f31...` differs from the current on-disk
bytes; MAIN uses the actual on-disk hash here and retains both values as evidence.

All ten leaf findings are retained unchanged in the leaf record. Disposition:

- `reviewer.result_review.001`–`.007`, `.010` (info): incorporated. Independent
  on-disk verification confirmed seven deliverables, 944-row per-model coverage
  with correct class breakdown and unique IDs, pre-label freeze, recomputed
  Spearman rho to machine precision (0.102477 / 0.121260 / 0.175126, n=943),
  distinct source-reported comparators, not-applicable Precision@k, 4ZFG H/L/A
  mapping with 0 exclusions, honest label-isolation disclosure, and modest
  positive results with no Kd/affinity claim.
- `reviewer.result_review.008` (warning, traceability): incorporated as a
  documentation correction. The assignment prose hash prefix for `run.json`
  (`5d3ad8ab...`) was inaccurate; actual on-disk SHA-256 is
  `65f4df9ccfca3d22260832137012b1dcf98769c7bc8569b99aecf257c68be5b2`.
  The validated `run.json` bytes are NOT edited. `run.json`'s own internal
  artifact checksums were independently verified by the reviewer and match.
  No numeric or scientific value changes.
- `reviewer.result_review.009` (warning, identity): incorporated as a
  documentation correction. The authoritative NATIVE leaf receipt is
  `sa-0-dde513ce`; `sa-0-9e0e0139` is the root `antibody-specialist-v2` run and
  `sa-0-fb5e9697` the coordinator. The leaf record's self-reported
  `native_run_id=sa-0-9e0e0139` is a copied root ID, not the leaf receipt; this
  addendum records the distinction without modifying the validated leaf record.
- Three coordinator findings (non-scientific, same two warnings plus hierarchy
  delivery note): incorporated here; no scientific scope changes.

No consequential scientific finding, no unresolved required defect, no stage
revalidation or artifact edit is needed. This addendum closes the traceability
warnings under an `accept_with_notes` review disposition.
