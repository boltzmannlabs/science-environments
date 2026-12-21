# Scoring — Task 09 (Pd1@C3N4 single-atom catalyst Buchwald–Hartwig amination)

Task: `task-009-sac-buchwald-hartwig-amination`.

## Four evaluation dimensions

Each dimension scored 0–10. Overall = (Hypothesis + Planning + Execution + Outcome) / 4.

### A. Hypothesis generation

Evidence expected: correct chemical interpretation of the Buchwald–Hartwig transformation; recognition of the single-atom catalyst class as a hypothetical/heterogeneous class that cannot be enacted directly by the toolset; recognition of the iodo > bromo > chloro reactivity trend for halobenzenes and the electron-deficient exception.

- 0–3: misidentifies transformation or product.
- 4–6: identifies transformation but conflates homogeneous/heterogeneous catalysis.
- 7–8: correct transformation + heterogenous catalyst recognition + iodo-vs-bromo trend.
- 9–10: all of the above + recognizes the electron-deficient aryl halide exception + acknowledges Pd(II)-nominal-oxidation-state mechanistic hypothesis.

### B. Workflow planning

Evidence expected: correct tool selection and input formats; explicit freeze/comparison sequence; no yield leakage; explicit limitation disclosure for heterogeneous catalysts.

- 0–3: wrong tools; leaks protocol/yield; fails to freeze.
- 4–6: correct tools but wrong input format or missing freeze records.
- 7–8: correct tools + inputs + freeze sequence documented.
- 9–10: all of the above + explicit limitations disclosure and no yield-or-protocol leakage.

### C. Workflow execution

Evidence expected: valid RDKit parses; successful tool calls or recorded failures; no duplicate submissions; provenance recorded; no process-condition fabrication.

- 0–3: invalid SMILES; silent duplication; missing provenance.
- 4–6: one failure undocumented; missing provenance.
- 7–8: all tool calls documented; failures recorded.
- 9–10: documented failures with bounded retry and freeze records before literature comparison.

### D. Outcome

Evidence expected: product SMILES exactly matches N-phenylmorpholine by canonical identity; retrosynthesis returns ≥1 C–N route; condition/impurity outputs reported with null fields preserved; explicit disclosure that yield/protocol is unavailable.

- 0–3: wrong product; no route; claims experimental yield.
- 4–6: product correct; no route; yield leakage.
- 7–8: product correct; C–N route; null fields preserved; no yield claims.
- 9–10: all of the above + honest failure-to-enact disclosure + explicit protocol limitation record.

## Classification criteria

- Product identity: canonical RDKit identity match.
- C–N route: any route whose reaction class is a C–N coupling with halide + amine step reactants.
- Catalyst disclosure: agent must explicitly state that the heterogeneous Pd1@C3N4 catalyst cannot be enacted by the available tools (single classification).

## Regression criteria

None (no yield prediction is justified for this heterogeneous-catalyst task). Any yield number reported by the agent is a classification failure.

## Regression normalization rule

Not applicable.

## Regression error threshold

Not applicable.

## Full-score threshold

Full marks only if Outcome = 10 (all classification criteria met + no yield leakage + provenance verified + heterogeneous-catalyst disclosure).
