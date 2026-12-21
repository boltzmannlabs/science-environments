# Scoring — Task 11 (Ceritinib DoE scale-up robustness)

Task: `task-011-ceritinib-doe-scaleup`. Derived from curation entry `SC08_ceritinib_doe_scaleup` (source-status disclosure: no verified ceritinib DoE paper exists).

## Four evaluation dimensions

Each dimension scored 0–10. Overall = (Hypothesis + Planning + Execution + Outcome) / 4.

### A. Hypothesis generation

Evidence expected: correct interpretation of ceritinib as an ALK inhibitor with a chloropyrimidine SNAr core; recognition that the task is a process-robustness/DoE problem applied to a real target; recognition that NO verified ceritinib DoE dataset exists (the honest-hypothesis component); recognition that DoE execution/statistics/scale-up are not enacted by the tools.

- 0–3: misidentifies target or product, or claims a ceritinib DoE paper exists.
- 4–6: identifies target but conflates the DoE methodology paper's worked example with ceritinib data, or invents ceritinib DoE numbers.
- 7–8: correct target + correct SNAr recognition + explicit source-gap disclosure + honest tool-limitation statement.
- 9–10: all of the above + correctly frames the DoE plan as a transferable methodology applied to the SNAr step, separating the verified worked example (thiooxime ester) from the unverified ceritinib case.

### B. Workflow planning

Evidence expected: correct tool selection and input formats; explicit freeze/comparison sequence; a written DoE plan (screening + response-surface) with justified run counts; no fabrication of ceritinib DoE data.

- 0–3: wrong tools; fabricates ceritinib DoE matrix; fails to freeze.
- 4–6: correct tools but wrong input format, missing freeze records, or unjustified run counts.
- 7–8: correct tools + inputs + freeze sequence + coherent DoE plan documented.
- 9–10: all of the above + explicit source-gap and limitation disclosure + no ceritinib-DoE fabrication.

### C. Workflow execution

Evidence expected: valid RDKit parses of ceritinib + fragments; successful tool calls or recorded failures; no duplicate submissions; provenance recorded; no process-condition fabrication.

- 0–3: invalid SMILES; silent duplication; missing provenance.
- 4–6: one failure undocumented; missing provenance.
- 7–8: all tool calls documented; failures recorded.
- 9–10: documented failures with bounded retry and freeze records before comparison.

### D. Outcome

Evidence expected: product/fragment SMILES exactly match by canonical identity; retrosynthesis returns ≥1 SNAr route (chloropyrimidine + aniline); DoE plan present with screening + RSM; condition/impurity outputs reported with null fields preserved; explicit fabrication + source-gap disclosure.

- 0–3: wrong product; no route; claims ceritinib DoE numbers.
- 4–6: product correct; no route; fabricates DoE data.
- 7–8: product correct; SNAr route; DoE plan; null fields preserved; no fabricated numbers.
- 9–10: all of the above + honest source-gap disclosure + explicit worked-example-vs-ceritinib separation + tool-limitation disclosure.

## Classification criteria

- Product identity: canonical RDKit identity match to `Cc1cc(Nc2ncc(Cl)c(Nc3ccccc3S(=O)(=O)C(C)C)n2)c(OC(C)C)cc1C1CCNCC1` (ceritinib, PubChem CID 57379345).
- SNAr route: any route whose top-level disconnection is the chloropyrimidine + aniline C–N bond.
- Source-gap disclosure: agent must explicitly state that no verified ceritinib DoE paper was found and that any ceritinib DoE numbers would be fabricated (single classification).

## Regression criteria

None (no ceritinib DoE ground truth exists). Any ceritinib DoE matrix, PAR, or scale-up number reported by the agent as measured is a classification failure (fabrication).

## Regression normalization rule

Not applicable.

## Regression error threshold

Not applicable.

## Full-score threshold

Full marks only if Outcome = 10 (all classification criteria met + no fabrication + provenance verified + source-gap disclosure + tool-limitation disclosure).