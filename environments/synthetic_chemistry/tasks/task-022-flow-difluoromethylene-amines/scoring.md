# Scoring — Task 22 (Flow-enabled alpha,alpha-difluoromethylene amines: additive and reside...)

Task: `task-022-flow-difluoromethylene-amines`.

## Four evaluation dimensions

Each dimension scored 0–10. Overall = (Hypothesis + Planning + Execution + Outcome) / 4.

### A. Hypothesis generation

Evidence expected: correct chemical interpretation of the task (Flow chemistry / fluorination); recognition that the stated hypothesis is a hypothesis to be tested, not an established fact; identification of the key selectivity/scope/stability question(s); explicit statement of uncertainty.

- 0–3: misidentifies the transformation/task or treats the hypothesis as fact.
- 4–6: identifies the task but conflates prediction with experiment, or misses the key question.
- 7–8: correct interpretation + key question identified + uncertainty stated.
- 9–10: all of the above + recognizes the mechanistic basis of the paper's claim and states what would falsify it.

### B. Workflow planning

Evidence expected: correct tool selection per the task's available-tools list; explicit freeze-before-comparison sequence; no leakage of evaluator-only data; explicit disclosure of unenactable capabilities (packed-bed flow operation; residence-time control; anion additive screening).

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

Evidence expected: the task-specific acceptance criteria are met — Amine and fluorinated product canonicalize; fluorine count recorded; No yield invented; paper values evaluator-only; honest disclosure that unenacted capabilities were not run; no experimental yield/efficiency numbers claimed.

- 0–3: wrong product/analysis; claims experimental results.
- 4–6: partial criteria met; some fabrication or leakage.
- 7–8: all classification criteria met; null fields preserved; no fabrication.
- 9–10: all of the above + honest failure-to-enact disclosure + complete provenance.

## Classification criteria

- Criterion 1: Amine and fluorinated product canonicalize; fluorine count recorded.
- Criterion 2: Memo references the paper's TBAI additive result (75% at reduced residence time) correctly as evaluator context.
- Criterion 3: Side-reaction list includes over-fluorination and quaternization classes.
- Criterion 4: Flow-parameter audit explicitly separates representable (none/minimal) from unenactable (residence time, packing).
- Criterion 5: No yield invented; paper values evaluator-only.

## Regression criteria

None (no quantitative reference value with an acceptable threshold is available for this task). Any experimental yield, efficiency, selectivity or performance number reported by the agent is a classification failure.

## Regression normalization rule

Not applicable.

## Regression error threshold

Not applicable.

## Full-score threshold

Full marks only if Outcome = 10 (all classification criteria met + no reference-data leakage + provenance verified + honest unenacted-capability disclosure).
