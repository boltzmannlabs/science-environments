# Task 06 — Workflow execution

**Phase status:** **Completed (historical; condition retry after failure)**

## What was executed

1. SMILES validation: 17/17 structures valid (RDKit).
2. Retrosynthesis: 55 routes; correct top route.
3. Forward prediction: top-1 = target, score 0.99999998.
4. Condition recommendation: 1 failed (HTTP 429/timeout); 1 retry succeeded.
5. Impurity prediction: 12 condition-blind candidates.
6. Local design campaign: 480 candidates; 12-run batch.
7. Frozen ReactionT5 yields: 13 estimates; solvent-blind ≤0.117 pp spread.
8. Curated ORD v2 search: 0 matching recipes.

## Recorded tool calls

| # | Job | Tool | Status |
|---:|---|---|---|
| 1 | 6b05593a… | retrosynthesis | completed |
| 2 | 6b058889… | forward_reaction | completed |
| 3a | 6b0588c2… | condition_recommendation | failed (429/timeout) |
| 3b | 6b07cb3f… | condition_recommendation | completed |
| 4 | 6b058ae6… | impurity_prediction | completed |
| 5 | local | reaction-optimize | completed |
| 6 | local | --yield-model | completed |
| 7 | local | --dataset ord-v2 | unsupported (0 matches) |

## Execution notes

- No accepted-but-pending job duplicated.
- One failed job retried as distinct new job (after rate limit).
- No new service job during packaging.
