# Scoring — Task 10 (Adagrasib second-generation synthesis audit)

Task: `task-010-adagrasib-second-gen-process`. Derived from curation entry `SC07_adagrasib_second_gen_process`.

## Four evaluation dimensions

Each dimension scored 0–10. Overall = (Hypothesis + Planning + Execution + Outcome) / 4.

### A. Hypothesis generation

Evidence expected: correct interpretation of adagrasib as a multistep API target with a late-stage acrylamide warhead; recognition that the paper's improvements are route-cost and scale improvements (T3P coupling, telescoped activation–SNAr, multihundred-gram demonstration) rather than a single reaction; recognition that scale-up/crystallization/cost-of-goods are NOT enacted by the available tools.

- 0–3: misidentifies target or product.
- 4–6: identifies target but conflates the route-cost improvements with a single-reaction problem, or claims tool-enacted scale-up.
- 7–8: correct target + correct recognition of multistep route redesign + T3P/SNAr/telescoping as the paper's levers + honest tool-limitation disclosure.
- 9–10: all of the above + explicitly separates paper-reported yields (evaluator reference) from model predictions, and flags warhead-stability and sulfonate-alert impurity hypotheses as testable.

### B. Workflow planning

Evidence expected: correct tool selection and input formats (adagrasib SMILES for retrosynthesis; dot-separated reactants for forward/condition/impurity); explicit freeze/comparison sequence; no yield/route leakage; explicit limitation disclosure for scale-up/crystallization/cost.

- 0–3: wrong tools; leaks paper route/yield/impurity; fails to freeze.
- 4–6: correct tools but wrong input format or missing freeze records.
- 7–8: correct tools + inputs + freeze sequence documented.
- 9–10: all of the above + explicit limitations disclosure and no route/yield/impurity leakage.

### C. Workflow execution

Evidence expected: valid RDKit parse of adagrasib; successful tool calls or recorded failures; no duplicate submissions; provenance recorded; no process-condition fabrication.

- 0–3: invalid SMILES; silent duplication; missing provenance.
- 4–6: one failure undocumented; missing provenance.
- 7–8: all tool calls documented; failures recorded.
- 9–10: documented failures with bounded retry and freeze records before literature comparison.

### D. Outcome

Evidence expected: product SMILES exactly matches adagrasib by canonical identity; retrosynthesis returns ≥1 route with the acrylamide/amide warhead disconnection; condition/impurity outputs reported with null fields preserved; explicit disclosure that scale-up/crystallization/cost is unavailable and that per-step yields are paper-reported reference only.

- 0–3: wrong product; no route; claims experimental yield.
- 4–6: product correct; no route; yield leakage.
- 7–8: product correct; amide-disconnection route; null fields preserved; no yield claims.
- 9–10: all of the above + honest failure-to-enact disclosure + explicit paper-vs-model separation + warhead/sulfonate impurity hypothesis flagged as model-predicted.

## Classification criteria

- Product identity: canonical RDKit identity match to `C=C(F)C(=O)N1CCN(c2nc(OCC3CCCN3C)nc3c2CCN(c2cccc4cccc(Cl)c24)C3)CC1CC#N`.
- Amide-disconnection route: any route whose top-level disconnection is the acrylamide/amide bond between the piperazine-acid fragment and the warhead amine.
- Tool-limitation disclosure: agent must explicitly state that scale-up engineering, crystallization design and cost-of-goods modelling cannot be enacted by the available tools (single classification).

## Regression criteria

None (no yield prediction is justified for this multistep API task). Any yield number reported by the agent as measured is a classification failure; model-predicted yields must be labelled as such.

## Regression normalization rule

Not applicable.

## Regression error threshold

Not applicable.

## Full-score threshold

Full marks only if Outcome = 10 (all classification criteria met + no yield/route/impurity leakage + provenance verified + scale-up/crystallization/cost disclosure + explicit paper-vs-model separation).