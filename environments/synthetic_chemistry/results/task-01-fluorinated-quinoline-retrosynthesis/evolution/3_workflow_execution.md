# Task 01 — Workflow execution

**Phase status:** **Completed (historical; no re-execution during packaging)**

## What was executed

1. Retrieved 16 model-generated routes and produced a sanitized all-route summary.
2. Traversal of each topN reaction tree with explicit transformation counts separated
   from reported `num_steps`; sanitized public derivative archived (no raw exports).
3. top0 step-by-step review: forward prediction, atom mapping, impurity prediction,
   condition recommendation — summarized WITHOUT backend handles.
4. Literature comparison: paper catalog, 32%-yield TBS-deprotection reference for a
   DIFFERENT substrate, two non-matching patent screening hits.
5. DOCX route-wise report + executable data-consistency tests built.

## Recorded tool calls

All historical; no live service call was made while packaging these folders.

| Stage | Tool/method | Status |
|---|---|---|
| Route generation | Boltzmann `retrosynthesis` (historical) | completed |
| Selected-route review | `forward_reaction`, `atom_mapping`, `impurity_prediction`, `condition_recommendation` (historical) | completed |
| RDKit validation | local RDKit | completed |
| DOCX + tests | python-docx, Python stdlib | completed |

## Execution notes / validation

- 16 routes with 56 reaction-node occurrences preserved (not deduplicated).
- top0 alone reviewed: 3 steps.
- Pure-Python tests pass; DOCX regenerable offline.
- No new platform job was run; no laboratory experiment performed.

## Failures / blocked items

- The original platform model version, training provenance, sampling parameters and
  reproducibility seed were never returned.
- Route yields are model outputs, not measured.
