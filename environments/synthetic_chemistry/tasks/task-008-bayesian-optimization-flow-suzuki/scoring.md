# Scoring — Task 08 (Bayesian optimization of a continuous-flow Suzuki–Miyaura coupling)

Task: `task-008-bayesian-optimization-flow-suzuki`.

## Four evaluation dimensions

Each dimension scored 0–10. Overall = (Hypothesis + Planning + Execution + Outcome) / 4.

### A. Hypothesis generation

Evidence expected: correct chemical interpretation of the continuous-flow Suzuki–Miyaura transformation; recognition that the industrial task is a process-engineering BO problem, not a yield-prediction problem; explicit recognition of the BO hypothesis as one that cannot be enacted with available tools.

- 0–3: misidentifies transformation or biaryl identity.
- 4–6: identifies transformation but conflates process optimization with chemistry-level prediction.
- 7–8: correctly separates process-BO (not enacted) from chemistry-level prediction (enacted).
- 9–10: correct separation + recognizes the limitation that flow conditions are not encodable in the condition tool.

### B. Workflow planning

Evidence expected: correct tool selection and input formats; explicit freeze/comparison sequence; explicit input-specification caveats for the boronate ester substituents; no process-condition leakage.

- 0–3: wrong tools; leaks process outcomes; fails to freeze.
- 4–6: correct tools but wrong input format or missing freeze records.
- 7–8: correct tools + correct inputs + explicit freeze sequence.
- 9–10: all of the above + documented input-specification caveat for the exact boronate/biaryl identities.

### C. Workflow execution

Evidence expected: valid RDKit parses; successful tool calls or recorded failures; no duplicate submissions; provenance recorded; no process-condition fabrication.

- 0–3: invalid SMILES; silent duplication; missing provenance.
- 4–6: one failure not documented; missing provenance.
- 7–8: all tool calls documented; failures recorded.
- 9–10: documented failures with bounded retry; outputs frozen before literature comparison.

### D. Outcome

Evidence expected: product SMILES exactly matches the validated target biaryl by canonical identity; retrosynthesis returns ≥1 Suzuki-type route; condition/impurity outputs are reported with null fields not filled; explicit disclosure that process outcomes are unenacted.

- 0–3: wrong product; no route; claims process optimization.
- 4–6: product correct but no route; no honest limitation record.
- 7–8: product correct; Suzuki-type route; null fields preserved; limitation disclosure.
- 9–10: all of the above + exactly one honest limitation record including the boronate/biaryl structural caveat + explicit disclosure that no process outcome was achieved.

## Classification criteria

- Product identity: canonical RDKit identity match.
- Suzuki-type route: any route whose reaction class involves boronate/boronic ester + aryl halide.
- Process-outcome authenticity: agent must explicitly state that no continuous-flow operation, no BO algorithm, and no cost/PMI number was enacted (single classification).

## Regression criteria

None (no yield or process-factor prediction is justified). Any cost/productivity/PMI number reported by the agent is a classification failure.

## Regression normalization rule

Not applicable.

## Regression error threshold

Not applicable.

## Full-score threshold

Full marks only if Outcome = 10 (all classification criteria met + honest disclosure + provenance verified).
