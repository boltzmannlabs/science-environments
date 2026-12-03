# Addendum to the frozen selection rule — tie convention clarification

**Status:** clarification only. The frozen `evaluation/selection_rule.json`
(bytes sha256 `b9bfcc10017611ecf31fc34b6964a187241f16c744609a4abb935acc533c50b3`)
and the already-validated `bundle/shortlist.csv` are NOT modified. This addendum
is issued in response to independent result-review finding `evidence_reviewer_v2.F1`.

## Clarified convention

The predeclared phrase "within-panel percentile rank (1 = best)" was executed as
**ordinal rank with an explicit ascending `candidate_id` tie-break within each
property**, followed by the declared final-score tie-break
(specificity D, then interface dG). This is the convention actually implemented
in `evaluation/assemble_bundle.py` and independently reproduced exactly by the
reviewer for all 10 shortlist rows (all property ranks and mean-rank scores).

An alternative average-percentile-rank reading of tied property values would
change RSV top-5 membership (`antibmpnn_09` in, `antibmpnn_08` out) without
changing HA membership. Both readings are computationally valid under the same
four measured values; no value in any table is affected. Because a rule change
after outcome inspection would be a post-hoc protocol change, the executed
ordinal convention is retained as the frozen one and this document records the
ambiguity and its resolution.

## Disposition

- F1: resolved by documentation; no regeneration of scientific outputs.
- F2–F6: verified with zero discrepancies; retained as supporting evidence.
- F7: accepted as declared provenance; hashes independently recomputed by MAIN
  against the ledger (`plan_sha256 94f188ac…`, `results_sha256 a6bf0fbe…`) and
  all 12 leaf-record artifact hashes independently verified.
