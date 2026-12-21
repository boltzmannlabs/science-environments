# Task 03 — Evolution summary (four-stage workflow)

**Task:** `task-003-indole-forward-prediction`
**Target:** Ten indole amide substrates (1a–1l)

## Four-stage mapping

| Stage | Planned | Actually performed | Outcome |
|---|---|---|---|
| 1. Hypothesis generation | Predict products for 10 substrates | 10 blind jobs; SI extraction for post-hoc reference | Hypothesis testable |
| 2. Workflow design | Substrate-only calls then post-hoc evaluation | As planned; solvent not encoded | Completed |
| 3. Workflow execution | Submit 10 jobs, freeze, evaluate | All historical; no re-run after disclosure | Completed (historical) |
| 4. Results | Exact-match + similarity per reaction | 0/10 exact; nearest ranks 0.4062–0.5333 | Not met; not validated |

## Stage status

| Stage | Status |
|---|---|
| Hypothesis generation | Complete |
| Workflow design | Complete |
| Workflow execution | Complete (historical) |
| Results | Complete (computational); 0/10 exact matches |

## Gaps / failures

- No exact-match predictions.
- Context not encoded; solvent/TFA/light not represented.
- Candidates omit C2 aryl group; 1a/1f/1j top-1 = starting material.

## Recommended next actions

1. Reconcile all transcribed candidates with original outputs (no re-submit).
2. Condition-aware re-evaluation in a separately labeled experiment.
3. Prospective holdout of diverse photoreactions with negative controls.
