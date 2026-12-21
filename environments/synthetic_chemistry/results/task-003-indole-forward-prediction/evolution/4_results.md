# Task 03 — Results

**Phase status:** **Completed (computational); 0/10 exact matches**

## Comparison table

| Input → reference | Candidates | Exact match | Closest similarity (original rank) |
|---|---:|---|---|
| 1a → 2a | 29 | No | 0.5333 (rank 2) |
| 1b → 2b | 28 | No | 0.5000 (rank 10) |
| 1c → 2c | 31 | No | 0.4062 (rank 15) |
| 1d → 2d | 30 | No | 0.4898 (rank 3) |
| 1e → 2e | 29 | No | 0.5106 (rank 3) |
| 1f → 2f | 30 | No | 0.4898 (rank 4) |
| 1g → 2g | 30 | No | 0.4898 (rank 4) |
| 1j → 2j | 30 | No | 0.4706 (rank 9) |
| 1k → 2k | 30 | No | 0.4444 (rank 15) |
| 1l → 2l | 30 | No | 0.4706 (rank 8) |

## Achievements

- 10 substrate-only predictions run and frozen.
- Full 297-entry transcription; all entries parse with RDKit.
- SI extraction substantiated reaction/product associations with yield data.

## Gaps and failures

- 0/10 exact matches; 0/10 top-1 correct.
- Context not encoded (no dioxane/TFA/light/atmosphere).
- Candidates omit the C2 aryl group; top-1 products for 1a, 1f, 1j were unchanged starting materials.
- 1d agent selection was an extrapolation, not a returned candidate.

## Improvements achieved

- Structure-level audit of what the model missed and why.
- Distinction of similarity vs identity vs agent-selected vs returned candidate.

## Pending actions

1. Reconcile transcribed candidates with original structured outputs.
2. Condition-aware assessment in a separately labeled experiment.
3. Prospective holdout / condition-aware rerun.

## Stage completion summary

| Stage | Status |
|---|---|
| Hypothesis generation | Complete |
| Workflow design | Complete |
| Workflow execution | Complete (historical) |
| Results | Complete (0 exact matches; not validated) |
