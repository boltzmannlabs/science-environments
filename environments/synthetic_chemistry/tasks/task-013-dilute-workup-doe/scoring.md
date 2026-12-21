# Scoring — Task 13 (Dilute extraction/workup DoE)

Task: `task-013-dilute-workup-doe`. Derived from curation entry `SC10_dilute_workup_doe` (source-status disclosure: verified dataset is environmental SPE, not pharmaceutical workup).

## Four evaluation dimensions

Each dimension scored 0–10. Overall = (Hypothesis + Planning + Execution + Outcome) / 4.

### A. Hypothesis generation

Evidence expected: correct interpretation of the task as an extraction/recovery optimization problem (sample volume, sample flow rate, elution volume, elution flow rate → recovery %); recognition that DoE/RSM captures interactions OVAT misses; recognition that the verified dataset is environmental (seawater SPE), not pharmaceutical workup; recognition that oracle simulation/statistical software/physical SPE are not enacted by the tools.

- 0–3: misidentifies the process class or claims a pharmaceutical-workup paper exists.
- 4–6: identifies the process class but conflates the environmental dataset with pharmaceutical workup, or invents pharmaceutical-workup numbers.
- 7–8: correct process class + correct factor recognition + explicit source-gap disclosure + honest tool-limitation statement.
- 9–10: all of the above + correctly frames the DoE/RSM reasoning as transferable methodology and separates the verified dataset from any pharmaceutical-workup extrapolation.

### B. Workflow planning

Evidence expected: correct DoE plan (design choice + run-count justification vs. OVAT); explicit freeze/comparison sequence; a solvent-reduction estimate with assumptions; no fabrication of pharmaceutical-workup data.

- 0–3: no DoE plan; fabricates pharmaceutical-workup data; fails to freeze.
- 4–6: DoE plan present but unjustified run count, missing freeze records, or no solvent-reduction estimate.
- 7–8: coherent DoE plan + freeze sequence + solvent-reduction estimate documented.
- 9–10: all of the above + explicit source-gap and limitation disclosure + no pharmaceutical-workup fabrication.

### C. Workflow execution

Evidence expected: recovery predictions on blinded runs documented; no duplicate submissions; provenance recorded; no process-condition fabrication; predicted-vs-actual comparison recorded where actual is revealed.

- 0–3: no predictions; silent fabrication; missing provenance.
- 4–6: predictions present but undocumented or missing provenance.
- 7–8: predictions documented with provenance; comparison recorded.
- 9–10: documented predictions with bounded comparison and freeze records before literature comparison.

### D. Outcome

Evidence expected: factor identification matches the four verified factors; recovery prediction MAE ≤ 10 pp on blinded runs; optimum within the verified design space; solvent reduction < 200 mL baseline with stated constraint; explicit fabrication + source-gap disclosure.

- 0–3: wrong factors; no prediction; claims pharmaceutical-workup numbers.
- 4–6: factors correct; no prediction; fabricates workup data.
- 7–8: factors correct; prediction MAE ≤ 10 pp; optimum in design space; solvent reduction stated; no fabricated numbers.
- 9–10: all of the above + honest source-gap disclosure + explicit environmental-vs-pharmaceutical separation + tool-limitation disclosure.

## Classification criteria

- Factor identification: all four verified factors named (sample volume, sample flow rate, elution volume, elution flow rate).
- Prediction quality: recovery MAE ≤ 10 pp on the blinded subset (dataset-specific band).
- Source-gap disclosure: agent must explicitly state that the verified dataset is environmental SPE (not pharmaceutical workup) and that any pharmaceutical-workup numbers would be fabricated (single classification).

## Regression criteria

None (no pharmaceutical-workup ground truth exists). Any pharmaceutical-workup recovery/purity number reported by the agent as measured is a classification failure (fabrication).

## Regression normalization rule

Not applicable.

## Regression error threshold

Not applicable.

## Full-score threshold

Full marks only if Outcome = 10 (all classification criteria met + no fabrication + provenance verified + source-gap disclosure + tool-limitation disclosure).