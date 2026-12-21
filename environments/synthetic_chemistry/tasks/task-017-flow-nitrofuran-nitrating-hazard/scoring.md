# Scoring — Task 17 (Continuous-flow nitrofurantoin/nifuroxazide synthesis with in-line ace...)

Task: `task-017-flow-nitrofuran-nitrating-hazard`.

## Four evaluation dimensions

Each dimension scored 0–10. Overall = (Hypothesis + Planning + Execution + Outcome) / 4.

### A. Hypothesis generation

Evidence expected: correct chemical interpretation of the task (Continuous flow / hazardous reagents); recognition that the stated hypothesis is a hypothesis to be tested, not an established fact; identification of the key selectivity/scope/stability question(s); explicit statement of uncertainty.

- 0–3: misidentifies the transformation/task or treats the hypothesis as fact.
- 4–6: identifies the task but conflates prediction with experiment, or misses the key question.
- 7–8: correct interpretation + key question identified + uncertainty stated.
- 9–10: all of the above + recognizes the mechanistic basis of the paper's claim and states what would falsify it.

### B. Workflow planning

Evidence expected: correct tool selection per the task's available-tools list; explicit freeze-before-comparison sequence; no leakage of evaluator-only data; explicit disclosure of unenactable capabilities (acetyl nitrate generator operation; residence-time/flow control; calorimetry and ARC screening).

- 0–3: wrong tools; leaks evaluator-only data; no freeze step.
- 4–6: correct tools but wrong input format or missing freeze records.
- 7–8: correct tools + inputs + freeze sequence documented.
- 9–10: all of the above + explicit unenactable-capability disclosure and no reference-data leakage.

### C. Workflow execution

Evidence expected: valid RDKit parses; successful tool calls or recorded failures with error text; no duplicate submissions; provenance recorded; no fabrication of experimental results.

- 0–3: invalid SMILES; silent duplication; missing provenance.
- 4–6: one failure undocumented; missing provenance.
- 7–8: all tool calls documented; failures recorded.
- 9–10: documented failures with bounded retry and freeze records before literature comparison.

### D. Outcome

Evidence expected: the task-specific acceptance criteria are met — All four nitrofuran structures parse and match by canonical identity; Explicit disclosure that flow chemistry and calorimetry are not enactable with the toolset; honest disclosure that unenacted capabilities were not run; no experimental yield/efficiency numbers claimed.

- 0–3: wrong product/analysis; claims experimental results.
- 4–6: partial criteria met; some fabrication or leakage.
- 7–8: all classification criteria met; null fields preserved; no fabrication.
- 9–10: all of the above + honest failure-to-enact disclosure + complete provenance.

## Classification criteria

- Criterion 1: All four nitrofuran structures parse and match by canonical identity.
- Criterion 2: Sequence map identifies the in-line acetyl nitrate generation step as a distinct unit operation.
- Criterion 3: Hazard features include at least: in-situ generation (no accumulation), residence-time control, in-line monitoring.
- Criterion 4: No reactor dimensioning, throughput or PMI numbers are invented; all such quantities labeled paper-reported or unavailable.
- Criterion 5: Explicit disclosure that flow chemistry and calorimetry are not enactable with the toolset.

## Regression criteria

None (no quantitative reference value with an acceptable threshold is available for this task). Any experimental yield, efficiency, selectivity or performance number reported by the agent is a classification failure.

## Regression normalization rule

Not applicable.

## Regression error threshold

Not applicable.

## Full-score threshold

Full marks only if Outcome = 10 (all classification criteria met + no reference-data leakage + provenance verified + honest unenacted-capability disclosure).
