# RUN-001 — Blind forward prediction for indole skeletal editing

## Evaluation framework

| Evaluation stage | Classification | Regression |
|---|---|---|
| Hypothesis generation | Valid | 7/10 |
| Workflow planning | Correct | 7/10 |
| Workflow execution | Successful | 7/10 |
| Outcome | Rejected | 3/10 |

Classification semantics: hypothesis 1=Valid, workflow_planning 1=Correct, workflow_execution 1=Successful, outcome 1=Accepted (task's stated objective meaningfully achieved). Regression is a 0–10 quality score, not a correctness flag. Integer classifications in evaluation.json must match these words.

## What the run accomplished

- Ten blind forward_reaction jobs were executed historically for indole amide substrates 1a–1g and 1j–1l; the tool did not encode supplied solvent/conditions (README.md, comparison_report.md).
- Manually transcribed candidate lists preserved original 1-based ranks: 29 candidates for 1a (transcribed_1a_candidates.csv) and 1b–1g/1j–1l (indole_literature_similarity_1b_to_1l.csv), all parsed with RDKit.
- Produced structured comparison vs literature products: Tanimoto (Morgan radius-2, 2048-bit) similarity for every returned candidate; none of 297 transcribed entries matched a literature product exactly.
- Produced a literature-gap analysis (indole_skeletal_editing_literature_gap_analysis.md, indole_literature_similarity_report.md) and a focused comparison with SI/reference mapping.
- Reconciled SI chemical names/assignments with the reaction/product pairing (1a–1g and 1j–1l → 2a–2g and 2j–2l).

## What was not accomplished

- The initially selected products did not match references; no exact match found across all 297 transcribed candidates (nearest ranks 2–17, similarity 0.406–0.533).
- Nine nearest candidates preserve the indole/secondary-amine side chain but omit the C2 aryl group; the 1c nearest retains an amide and has a C2 formyl.
- No experimental verification; similarity is not probability, yield or feasibility. The original 1d selection was an agent extrapolation, not a returned candidate.
- SI chemical names/assignments support pairing but graphical structures were not independently digitized; full raw outputs were not archived.

## Regression scores rationale

- **Hypothesis generation (7/10):** Blind prediction framed as an accuracy-vs-reference check; the blind boundary was respected (references not sent back to the predictor).
- **Workflow planning (7/10):** Ten blind jobs followed by post hoc RDKit canonical-SMILES comparison and Tanimoto resemblance were well-structured; candidate ranks preserved separately from assistant selections.
- **Workflow execution (7/10):** Ten jobs completed; 297 candidates transcribed and scored; all transcribed SMILES parsed with RDKit.
- **Outcome (3/10):** No exact match across 297 entries; no selected product matched; nearest candidates omit the C2 aryl group.

## Evidence boundary

This run is a documentary synthesis of existing sanitized artifacts (existing README.md, comparison_report.md, achievements, gaps, task_record.json and benchmarks/task-003-indole-forward-prediction/achieved_metrics.json). No new model job, wet-lab experiment, or exact-pair literature yield was run or consulted. All model-predicted yields, scores and design candidates are predictions, not measurements. Experimental comparison metrics remain null in the source files and are not filled in here. The titles and classifications reflect what the original artifacts explicitly support.

---

Links: [../README.md](../README.md) · [../evolution/README.md](../evolution/README.md) · [../../README.md](../../README.md)
