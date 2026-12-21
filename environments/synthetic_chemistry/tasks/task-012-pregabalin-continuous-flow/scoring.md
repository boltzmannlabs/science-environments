# Scoring — Task 12 (Pregabalin continuous-flow synthesis)

Task: `task-012-pregabalin-continuous-flow`. Derived from curation entry `SC09_pregabalin_continuous_flow`.

## Four evaluation dimensions

Each dimension scored 0–10. Overall = (Hypothesis + Planning + Execution + Outcome) / 4.

### A. Hypothesis generation

Evidence expected: correct interpretation of pregabalin as a chiral γ-amino acid whose key step is an asymmetric conjugate (Michael) addition of dimethyl malonate to an aliphatic nitroalkene; recognition of the three flow categories (Michael addition / nitro hydrogenation / telescoped flow) from the verified review; recognition that catalyst immobilization (POP-bound Ni) improves robustness vs. leaching MCM-41 Ni; recognition that flow-reactor physics and sustainability metrics are not enacted by the tools.

- 0–3: misidentifies target or product, or misstates the key step.
- 4–6: identifies target but conflates batch/flow, or claims tool-enacted flow operation.
- 7–8: correct target + correct conjugate-addition recognition + immobilization-vs-leaching hypothesis + honest tool-limitation disclosure.
- 9–10: all of the above + recognizes the time-quality frontier framing and the batch-vs-flow impurity direction hypothesis (some impurities shrink, some grow), and separates review-reported numbers from model predictions.

### B. Workflow planning

Evidence expected: correct tool selection and input formats; explicit freeze/comparison sequence; a written flow-process plan (residence time × T × concentration) with a stated time-quality frontier; no yield leakage; explicit limitation disclosure for flow-reactor operation.

- 0–3: wrong tools; leaks review comparison data; fails to freeze.
- 4–6: correct tools but wrong input format or missing freeze records.
- 7–8: correct tools + inputs + freeze sequence + coherent flow plan documented.
- 9–10: all of the above + explicit limitations disclosure and no review-data leakage.

### C. Workflow execution

Evidence expected: valid RDKit parses; successful tool calls or recorded failures; no duplicate submissions; provenance recorded; no process-condition fabrication.

- 0–3: invalid SMILES; silent duplication; missing provenance.
- 4–6: one failure undocumented; missing provenance.
- 7–8: all tool calls documented; failures recorded.
- 9–10: documented failures with bounded retry and freeze records before literature comparison.

### D. Outcome

Evidence expected: product SMILES exactly matches pregabalin by canonical identity; retrosynthesis returns ≥1 conjugate-addition (C–C) route; flow plan present; condition/impurity outputs reported with null fields preserved; explicit disclosure that flow-reactor simulation and sustainability metrics are unavailable and that yields are review-reported reference only.

- 0–3: wrong product; no route; claims experimental yield.
- 4–6: product correct; no route; yield leakage.
- 7–8: product correct; C–C route; flow plan; null fields preserved; no yield claims.
- 9–10: all of the above + honest failure-to-enact disclosure + explicit review-vs-model separation + impurity-direction hypothesis flagged as model-predicted.

## Classification criteria

- Product identity: canonical RDKit identity match to `CC(C)CC(CN)CC(=O)O` (pregabalin, C8H17NO2).
- Conjugate-addition route: any route whose top-level disconnection is the C–C bond formed by malonate addition to the nitroalkene.
- Tool-limitation disclosure: agent must explicitly state that flow-reactor simulation, residence-time optimization and sustainability-metric computation cannot be enacted by the available tools (single classification).

## Regression criteria

None (no flow-process yield prediction is justified for this task). Any yield number reported by the agent as measured is a classification failure; model-predicted yields must be labelled as such.

## Regression normalization rule

Not applicable.

## Regression error threshold

Not applicable.

## Full-score threshold

Full marks only if Outcome = 10 (all classification criteria met + no yield leakage + provenance verified + flow-reactor limitation disclosure + explicit review-vs-model separation).