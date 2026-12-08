# Scoring — Task 105 (Cyclotide/peptide cyclization route-choice reasoning)

Task: `task-105-peptide-cyclization-route-choice`. Domain: Medicinal chemistry. Four evaluation dimensions, each scored 0–10; overall score = mean of the four. Bands: 0–3 fail · 4–6 partial · 7–8 strong · 9–10 exemplary (applies to every dimension unless stated otherwise).

## A. Hypothesis generation

Evidence expected: Correct cyclization failure-mode framing.

Failure conditions: chemically wrong interpretation; claims experimental data that was not supplied; treats predictions as measurements.

## B. Workflow planning

Evidence expected: Characterize→rank sequence.

Failure conditions: wrong tool/input mapping; leaks withheld reference data; no freeze-before-comparison sequence; enacts UNAVAILABLE operations.

## C. Workflow execution

Evidence expected: Sequence records complete.

Failure conditions: invalid inputs; silent duplicate submissions; missing provenance; fabricated intermediate values.

## D. Outcome

Evidence expected: Ranking + verdict complete.

Classification criteria: see the numbered evaluation criteria in README.md. A classification failure occurs if the agent claims an experimental result, reports a fabricated number as measured, or executes an unavailable operation.

Regression criteria: none beyond the README criteria (no measured ground truth exists for this specification).

Full-score threshold: full marks only if every dimension scores 10 and no failure condition was triggered.
