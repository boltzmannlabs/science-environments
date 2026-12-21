# Scoring — Task 14 (Shared synthetic routes for multiple APIs)

Task: `task-014-shared-api-routes`. Derived from curation entry `SC11_shared_routes_multiple_apis` (source-status disclosure: no single multi-API shared-route paper; grounded on the verified clonidine flow paper + AED multi-API review).

## Four evaluation dimensions

Each dimension scored 0–10. Overall = (Hypothesis + Planning + Execution + Outcome) / 4.

### A. Hypothesis generation

Evidence expected: correct interpretation of the task as shared-route / common-intermediate detection across an API portfolio; recognition that isothiocyanate/thiourea building blocks are shared across guanidine/imidazoline APIs (clonidine family) and that a modular flow platform (Seeberger-style) serves multiple γ-amino acid APIs; recognition that portfolio optimization/economic modelling/flow simulation are not enacted by the tools; separation of the verified clonidine/AED evidence base from any fabricated single-paper economic analysis.

- 0–3: misidentifies the task or claims a single multi-API shared-route paper exists.
- 4–6: identifies the task but conflates the verified evidence base with a single paper, or fabricates portfolio economics.
- 7–8: correct task + correct shared-intermediate hypothesis + explicit source-gap disclosure + honest tool-limitation statement.
- 9–10: all of the above + correctly frames the shared-route logic as cross-API common-intermediate detection and separates verified evidence from model-predicted economics.

### B. Workflow planning

Evidence expected: correct tool selection and input formats (one retrosynthesis job per API); explicit freeze/comparison sequence; a portfolio-level shared-route plan with economic-ranking assumptions stated; no yield leakage; explicit limitation disclosure for portfolio optimization/economic modelling/flow simulation.

- 0–3: wrong tools; leaks verified shared-platform details; fails to freeze.
- 4–6: correct tools but wrong input format or missing freeze records.
- 7–8: correct tools + inputs + freeze sequence + coherent portfolio plan with stated cost assumptions.
- 9–10: all of the above + explicit limitations disclosure and no verified-detail leakage.

### C. Workflow execution

Evidence expected: valid RDKit parses for all five APIs + shared-building-block set; successful tool calls or recorded failures; no duplicate submissions; provenance recorded; no process-condition fabrication.

- 0–3: invalid SMILES; silent duplication; missing provenance.
- 4–6: one failure undocumented; missing provenance.
- 7–8: all tool calls documented; failures recorded.
- 9–10: documented failures with bounded retry and freeze records before literature comparison.

### D. Outcome

Evidence expected: all five API SMILES match by canonical identity; retrosynthesis returns ≥1 route per API; ≥1 shared intermediate supporting ≥2 APIs identified; duplicated-step savings quantified with assumptions; economic ranking with stated cost model; null fields preserved; explicit disclosure that portfolio optimization/economic modelling/flow simulation are not enacted.

- 0–3: wrong products; no route; claims paper-verified portfolio economics.
- 4–6: products correct; no shared intermediate; fabricated economics.
- 7–8: products correct; shared intermediate identified; savings quantified; economic ranking with stated assumptions; null fields preserved.
- 9–10: all of the above + honest source-gap disclosure + explicit verified-vs-model separation + tool-limitation disclosure.

## Classification criteria

- Product identity: canonical RDKit identity match for all five APIs (clonidine `NC1=NCCN1c1c(Cl)cccc1Cl`, pregabalin `CC(C)CC(CN)CC(=O)O`, phenibut `NC(CC(=O)O)Cc1ccccc1`, baclofen `NC(CC(=O)O)Cc1ccc(Cl)cc1`, rolipram `COc1ccc(C2CNC(=O)C2)cc1OC1CCCC1`).
- Shared-intermediate detection: ≥ 1 intermediate serviceable by ≥ 2 APIs (e.g., isothiocyanate/thiourea family for the clonidine group; modular γ-amino-acid platform for the Seeberger four).
- Tool-limitation disclosure: agent must explicitly state that portfolio optimization, economic modelling and flow-reactor simulation cannot be enacted by the available tools (single classification).

## Regression criteria

None (no single multi-API shared-route economic ground truth exists). Any portfolio cost/savings number reported by the agent as paper-verified is a classification failure; model-predicted economics must be labelled as such with stated assumptions.

## Regression normalization rule

Not applicable.

## Regression error threshold

Not applicable.

## Full-score threshold

Full marks only if Outcome = 10 (all classification criteria met + no fabricated economics + provenance verified + source-gap disclosure + tool-limitation disclosure).