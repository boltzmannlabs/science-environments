# Task 02 — Workflow execution

**Phase status:** **Completed (historical; artifacts now recovered)**

## What was executed

1. A/M computational screening: 19 paths and 59 reaction nodes screened; 19/19 provisional root matches.
2. Parent racemic ibuprofen: separate recovered run with 7 routes / 25 step comparisons; comparator patents US3385886A Example 4, EP0337803A1, US5166418A.
3. Documentary literature comparison across all cases.

## Recorded tool calls

| Stage | Tool/method | Status |
|---|---|---|
| Route generation | Boltzmann `retrosynthesis` (historical) | completed |
| RDKit root/SMILES check | local RDKit | completed |
| Literature comparison | documentary review | completed (A/M + parent) |
| Racemic recovery | sanitized derivative recovery | completed |

## Execution notes

- No new model jobs or wet-lab experiments were run during packaging.
- Original exports are historical; packaging is sanitized derivative assembly.
- The parent run was recovered from prior records, not re-submitted.
