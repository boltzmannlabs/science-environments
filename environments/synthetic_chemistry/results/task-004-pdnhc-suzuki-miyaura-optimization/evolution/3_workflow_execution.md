# Task 04 — Workflow execution

**Phase status:** **Completed (historical; 3 condition failures)**

## What was executed

1. RDKit validation: three supplied SMILES valid, canonical identity retained.
2. Retrosynthesis: 5 routes (3 Suzuki, 2 Negishi); exact pair NOT in top 5.
3. Forward prediction: top-1 = target, score 1.0, feasibility 0.9934.
4. Impurity prediction: 15 candidates; 9 retained.
5. Condition recommendation: 3 failures (HTTP 429); 1 success.
6. Order-sensitivity probe: reversed order yields 22.066–77.420%, no catalyst/base; rejected.
7. Parrot external: 15 predictions; top-1 toluene log score −1.3208; not adopted.
8. Pd-NHC local design: 8 named families; heuristic scores 0.55/0.75.
9. Loading-aware frozen yield: 8.105–8.886%; identical across loadings.
10. Persistent campaign: id `a19bfc94…`; 6 reserved; 0 measurements.

## Recorded tool calls

| # | Call ID | Tool | Status |
|---:|---|---|---|
| 1 | 6b053cb3a… | retrosynthesis | completed |
| 2 | 6b053cb88… | forward_reaction | completed |
| 3 | 6b0540db… | impurity_prediction | completed |
| 4a–c | 6b0540e0…, 6b0543a9…, 6b058bc6… | condition_recommendation | **failed ×3** (HTTP 429) |
| 4d | 6b07c97c… | condition_recommendation | completed |
| 5 | 6b07dac0… | condition_recommendation (reversed) | completed; invalid; rejected |
| 6 | parrot-uspto-sc01 | Parrot | completed; not adopted |
| 7 | parrot-reaxys-attempt | Parrot Reaxys | unavailable (license-gated) |
| 8 | local-ro-nhc-plan | reaction-optimize | completed |
| 9 | local-ro-nhc-yield-attempt | reaction-optimize | completed; 0/9 yields |
| 10 | local-ro-loading-v4 | reaction-optimize | completed |
| 11 | campaign create/next | campaign_cli | completed; 0 measurements |

## Execution notes

- No new job run during packaging.
- All outputs frozen before literature comparison.
