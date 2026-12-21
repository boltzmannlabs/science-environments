# Task 05 — Results

**Phase status:** **Completed (computational); partial / NOT_EVALUABLE**

## Key metrics

| Metric | Value |
|---|---|
| Conditions returned | 10 |
| Catalyst constraint met | No (all `catalyst_name: []`) |
| Microwave heating returned | No |
| Time returned | No |
| Yield range | 53.52–60.67% (5 distinct values) |
| Top-1 score / feasibility / yield | 0.6664 / 0.86 / 56.81% |
| Literature sources verified | 5 (L1–L5) |
| Design space | 192 candidates; 8 diverse designs |
| Persistent campaign | `cc551cb4…`; 4 reserved; 0 measurements |
| Prior-yield seeding | 10 rows, excluded + QC flags; 0 reviewed |
| Bayesian fits | 0 |
| Experimental metrics | None (all null) |

## Achievements

- 10 conditions returned with native scores preserved.
- Constraint audit explicitly rejected the non-catalytic output.
- Five contextual literature sources verified with verbatim evidence.
- Two optimizer campaigns built (catalytic + prior-seeded).

## Gaps and failures

- Core deliverable not met: no catalyst-bearing, microwave-timed condition.
- Designated 2025 HTE paper unidentified.
- No measurements; no Bayesian fit.
- Yields non-discriminating (5 values repeat across 10 conditions).

## Improvements achieved

- Constraint detection succeeded.
- Prior-yield handling avoided contamination (explicitly rejected `reviewed` variant).
- Catalytic coverage restored via local optimizer (3 families).

## Pending actions

1. Obtain the designated 2025 HTE paper / SI.
2. Supply real substrate matrix and condition bounds.
3. Catalytic + microwave-aware condition recommendation.
4. Record reviewed measurements for ≥4 candidates; run Bayesian fit.

## Stage completion summary

| Stage | Status |
|---|---|
| Hypothesis generation | Complete |
| Workflow design | Complete |
| Workflow execution | Complete (historical) |
| Results | Complete (computational); NOT_EVALUABLE |
