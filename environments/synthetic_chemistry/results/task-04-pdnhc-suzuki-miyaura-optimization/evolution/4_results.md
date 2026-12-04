# Task 04 — Results

**Phase status:** **Completed (computational); partial overall**

## Key metrics

| Metric | Value |
|---|---|
| Top-1 exact target match | 1/1 |
| Forward score / feasibility | 1.0 / 0.9934 |
| Candidates returned | 30 |
| Routes | 5 (3 Suzuki, 2 Negishi) |
| Exact pair in top-5 | No (R2 partially compatible only) |
| Conditions returned | 10 |
| Native predicted yield (C1) | 32.338% |
| Feasibility C1 | 0.78 |
| Nominal highest-yield (rejected) | 47.447% (feasibility 0.20) |
| Reversed-order yield range | 22.066–77.420% (invalid) |
| Parrot predictions | 15 (top: toluene, log score −1.3208) |
| Pd-NHC design candidates | 8 (all Pd-NHC) |
| Loading-aware yields | 9 available (8.105–8.886%) |
| Loading-sensitive yield | No — identical across loadings |
| Campaign reservation | 6 reserved; 0 measurements |

## Achievements

- Correct product connectivity (top-1 match).
- Side-product classes recovered (over-coupling, homocoupling, protodehalogenation).
- 8 named Pd-NHC families (literature-supported).
- Provenance recorded; failure modes documented.

## Gaps and failures

- Exact reactant pair absent from top 5 retrosynthesis routes.
- 3 condition-recommendation failures (HTTP 429).
- Yield weakly condition-specific (8/10 share 32.338%).
- Frozen yield model ignores loading; no retention computable.
- Parrot top-6 lacks Pd.

## Improvements achieved

- Order-sensitivity probe rejected invalid high-yield records.
- Frozen output freeze before literature comparison.

## Pending actions

1. Measured HTE campaign (6 reservation) under approved protocol.
2. Reduced-loading retention study (≥90% target).
3. Loading-aware yield model (mol% as feature).
4. Benchmark validation in non-blind stage only.

## Stage completion summary

| Stage | Status |
|---|---|
| Hypothesis generation | Complete |
| Workflow design | Complete |
| Workflow execution | Complete (historical; 3 condition failures) |
| Results | Complete (computational); partial overall |
