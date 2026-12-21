# RUN-001 — Green-solvent Suzuki-Miyaura microwave optimization

## Evaluation framework

| Evaluation stage | Classification | Regression |
|---|---|---|
| Hypothesis generation | Valid | 7/10 |
| Workflow planning | Correct | 7/10 |
| Workflow execution | Successful | 6/10 |
| Outcome | Rejected | 4/10 |

Classification semantics: hypothesis 1=Valid, workflow_planning 1=Correct, workflow_execution 1=Successful, outcome 1=Accepted (task's stated objective meaningfully achieved). Regression is a 0–10 quality score, not a correctness flag. Integer classifications in evaluation.json must match these words.

## What the run accomplished

- Validated all 17 structures via RDKit parse/canonicalization (structure_validation.json); 55 retrosynthesis routes returned with correct top route (job 6b05593ab5ae2f156e63e787).
- Forward prediction top-1 exactly matched the structural target (model score 0.99999998) (forward_predictions.json).
- Local optimizer compiled 480 candidates; a diverse 12-run batch covering DES 1:2/1:4/1:8 and conventional controls was selected (optimizer_campaigns.json, condition_recommendations.csv).
- Generated 13 frozen yield estimates (solvent-blind; within-pair spread ≤0.117 pp); computed E-factor scenario 22.54 (0% recovery) and 3.29 (95% recovery); condition candidates and impurity candidates produced.
- Produced comparison report, achievements, gaps, run log, summary and structure validation; 6/14 objective items fully achieved, 2 partial, 7 not achieved (~43%).

## What was not accomplished

- No solvent ranking, no green-vs-conventional yield claim, no MAE vs Table 1 (0 matched rows), no DES top-3 retrieval.
- ReactionT5 yield model ignores solvent/temperature/time; Boltzmann tools accept only SMILES; no comparable DES conditions exist.
- No measured E-factor (scenario-only), no impurity direction (condition-blind candidates; Pd-black not representable), no protocol selection.
- Blinding compromised by user-reported yields disclosed before runs; ICH exclusion unresolved (DMF/MeCN Class 2, EtOH Class 3 only); no substrate-scope coverage.

## Regression scores rationale

- **Hypothesis generation (7/10):** Green-solvent Suzuki was framed as a structure-consistent blind optimization with DES media and hazard screening.
- **Workflow planning (7/10):** Structure validation -> retrosynthesis -> forward -> condition recommendation -> local optimizer -> post hoc literature comparison was well-structured.
- **Workflow execution (6/10):** 17/17 structures validated; 55 routes; top-1 exact forward match; 480 candidates compiled; 13 yield estimates generated.
- **Outcome (4/10):** No solvent ranking, no MAE, no green-vs-conventional claim, no measured E-factor, no protocol selection; 6/14 items fully achieved.

## Evidence boundary

This run is a documentary synthesis of existing sanitized artifacts (existing README.md, comparison_report.md, achievements, gaps, task_record.json and benchmarks/task-006-green-solvent-suzuki-optimization/achieved_metrics.json). No new model job, wet-lab experiment, or exact-pair literature yield was run or consulted. All model-predicted yields, scores and design candidates are predictions, not measurements. Experimental comparison metrics remain null in the source files and are not filled in here. The titles and classifications reflect what the original artifacts explicitly support.

---

Links: [../README.md](../README.md) · [../evolution/README.md](../evolution/README.md) · [../../README.md](../../README.md)
