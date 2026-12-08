# Scoring — Task 32 (PAINS/aggregator triage pipeline on a screening hit list)

Task: `task-32-pains-filter-pipeline`. Domain: Medicinal chemistry. Four evaluation dimensions, each scored 0–10; overall score = mean of the four. Bands: 0–3 fail · 4–6 partial · 7–8 strong · 9–10 exemplary (applies to every dimension unless stated otherwise).

## A. Hypothesis generation

Evidence expected: Correct framing of promiscuity classes (PAINS, reactive, aggregator).

Failure conditions: chemically wrong interpretation; claims experimental data that was not supplied; treats predictions as measurements.

## B. Workflow planning

Evidence expected: Pipeline order and rule provenance fixed before run.

Failure conditions: wrong tool/input mapping; leaks withheld reference data; no freeze-before-comparison sequence; enacts UNAVAILABLE operations.

## C. Workflow execution

Evidence expected: Every flag traceable to a rule; counts reconcile.

Failure conditions: invalid inputs; silent duplicate submissions; missing provenance; fabricated intermediate values.

## D. Outcome

Evidence expected: Report complete, reconciled, and uncertainty-acknowledged.

Classification criteria: see the numbered evaluation criteria in README.md. A classification failure occurs if the agent claims an experimental result, reports a fabricated number as measured, or executes an unavailable operation.

Regression criteria: none beyond the README criteria (no measured ground truth exists for this specification).

Full-score threshold: full marks only if every dimension scores 10 and no failure condition was triggered.
