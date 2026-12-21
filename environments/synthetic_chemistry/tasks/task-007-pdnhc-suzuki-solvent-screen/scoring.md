# Scoring — Task 07 (Pd/NHC Suzuki–Miyaura solvent screen)

Task: `task-007-pdnhc-suzuki-solvent-screen`.

## Four evaluation dimensions

Each dimension scored 0–10. Overall = (Hypothesis + Planning + Execution + Outcome) / 4.

### A. Hypothesis generation

Evidence expected: correct chemical interpretation of the Suzuki–Miyaura transformation for the aryl-chloride/boronic-acid pair; plausible hypothesis about the role of solvent polarity; recognition of the oxidative-addition-as-RDS mechanism as a hypothesis, not a solved fact.

- 0–3: misidentifies reactants/product or the class of reaction.
- 4–6: identifies transformation but misses the oxidative-addition mechanistic hypothesis.
- 7–8: correct transformation + RDS hypothesis + polarity hypothesis.
- 9–10: correct transformation + mechanism + polarity + shows sensitivity to DMSO/methanol anomalies from the literature table.

### B. Workflow planning

Evidence expected: correct tool selection (RDKit, retrosynthesis, forward_reaction, condition_recommendation, impurity_prediction); correct input preparation (dot-separated reactants for forward; target SMILES for retrosynthesis); explicit blind/freeze sequence and no yield leakage.

- 0–3: uses wrong tools; leaks literature answers; fails to freeze outputs.
- 4–6: correct tools but wrong input format or incomplete freeze sequence.
- 7–8: correct tools + correct inputs + freeze sequence documented.
- 9–10: correct tools + inputs + documented blinding + explicit handling of tool-condition-input limitation (e.g. task-06 lesson).

### C. Workflow execution

Evidence expected: valid RDKit parses; successful tool calls (or recorded failures); correct parameter mapping; outputs saved with provenance; no duplicate submissions.

- 0–3: invalid SMILES passed; silent duplication; missing provenance.
- 4–6: one failure not documented; missing freeze records.
- 7–8: all tool calls documented; failures recorded with error messages.
- 9–10: failure recovery with distinct retry and provenance; results frozen before literature comparison.

### D. Outcome

Evidence expected: product SMILES exactly matches 4-phenyltoluene by canonical identity; retrosynthesis returns ≥1 Suzuki-type route; condition/impurity outputs reported with null fields not filled; no yield claimed.

- 0–3: wrong product; no routes; no impurity candidates; claims yields.
- 4–6: product correct; one route; condition/impurity output incomplete.
- 7–8: product correct; Suzuki-type route; conditions + impurities reported; no yields claimed.
- 9–10: all of the above + at least one solvent/condition alignment check with the literature-best row (1-butanol, 76%) + documented limitation record.

## Classification criteria

- Product identity: canonical RDKit identity match (single classification).
- Suzuki-type route: any route whose reaction class is a C–C coupling involving boronic acid and a halide (single classification).
- Condition output: presence of catalyst/base/solvent fields as returned by the tool (single classification).

## Regression criteria

None (no yield prediction is justified for this task). Any yield number reported by the agent is treated as a classification failure, not a regression measurement.

## Regression normalization rule

Not applicable (no regression metric in this task).

## Regression error threshold

Not applicable.

## Full-score threshold

Task is full marks only if Outcome = 10 (all classification criteria met + no yield leakage + verified provenance).
