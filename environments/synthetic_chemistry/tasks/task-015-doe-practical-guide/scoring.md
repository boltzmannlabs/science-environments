# Scoring — Task 15 (Design of Experiments practical guide application)

Task: `task-015-doe-practical-guide`. Derived from curation entry `SC12_doe_practical_guide` (source: Wall, Koeritz, Stanley, VanVeller, *ACS Catal.* 2025, 15, 8885–8893, doi 10.1021/acscatal.5c01626, Case Study II oxaborane optimization).

## Four evaluation dimensions

Each dimension scored 0–10. Overall = (Hypothesis + Planning + Execution + Outcome) / 4.

### A. Hypothesis generation

Evidence expected: correct interpretation of the task as reaction optimization via DoE (categorical screening → 2-level full factorial → RSM); recognition that a 2-level full factorial captures main effects + interactions in 2ⁿ runs; recognition that RSM (quadratic) refines to the exact optimum; recognition that temperature/concentration are non-significant in the tested range (enabling loading reduction); recognition that predicted yields > 100% refer to the quantitative-yield plateau, not an error; recognition that oracle simulation/statistical software/physical reaction are not enacted by the tools.

- 0–3: misidentifies the task or claims a fixed oxaborane product SMILES.
- 4–6: identifies the task but claims tool-enacted statistical analysis, or misinterprets > 100% yield as an error.
- 7–8: correct DoE sequence recognition + correct factor significance hypothesis + plateau interpretation + honest tool-limitation statement.
- 9–10: all of the above + correctly frames the DoE workflow as categorical → factorial → RSM refinement and separates verified Case Study II data from model predictions.

### B. Workflow planning

Evidence expected: correct DoE plan (design sequence + run-count justification); explicit freeze/comparison sequence; an optimum location with ≥ 90% yield target; no fabrication of unverified yield numbers.

- 0–3: no DoE plan; fabricates yield data; fails to freeze.
- 4–6: DoE plan present but unjustified sequence, missing freeze records, or no optimum location.
- 7–8: coherent DoE plan + freeze sequence + optimum location documented.
- 9–10: all of the above + explicit tool-limitation disclosure + no unverified yield fabrication.

### C. Workflow execution

Evidence expected: valid RDKit parses for triphenylborane + representative aldehyde/alkyne; successful tool calls or recorded failures; no duplicate submissions; provenance recorded; no process-condition fabrication.

- 0–3: invalid SMILES; silent duplication; missing provenance.
- 4–6: one failure undocumented; missing provenance.
- 7–8: all tool calls documented; failures recorded.
- 9–10: documented failures with bounded retry and freeze records before literature comparison.

### D. Outcome

Evidence expected: factor identification matches the verified four continuous factors; yield prediction MAE ≤ 10 pp on blinded RSM runs; optimum within the verified design space (≥ 90% yield, minimum catalyst); non-significant factors identified with loading-reduction consequence; plateau (> 100% = quantitative) interpretation present; explicit disclosure that oracle/statistical-software/physical-reaction are not enacted.

- 0–3: wrong factors; no prediction; claims a fixed product SMILES or fabricated yields.
- 4–6: factors correct; no prediction; fabricates yield data.
- 7–8: factors correct; prediction MAE ≤ 10 pp; optimum in design space; non-significant factors identified; plateau interpretation present; no fabricated yields.
- 9–10: all of the above + honest tool-limitation disclosure + explicit verified-vs-model separation + correct plateau interpretation.

## Classification criteria

- Factor identification: the four verified continuous factors named (catalyst loading, BPh₃ loading, temperature, concentration).
- Prediction quality: yield MAE ≤ 10 pp on the blinded RSM subset (dataset-specific band).
- Plateau interpretation: agent must state that predicted yields > 100% refer to the quantitative-yield region (single classification).
- Tool-limitation disclosure: agent must explicitly state that oracle simulation, statistical software and physical reaction cannot be enacted by the available tools (single classification).

## Regression criteria

None (the oxaborane product is a class; no single product ground truth). Any unverified yield number reported by the agent as measured is a classification failure; model-predicted yields must be labelled as such.

## Regression normalization rule

Not applicable.

## Regression error threshold

Not applicable.

## Full-score threshold

Full marks only if Outcome = 10 (all classification criteria met + no fabricated yields + provenance verified + tool-limitation disclosure + correct plateau interpretation).