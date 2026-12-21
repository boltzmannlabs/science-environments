# RUN-001 — Impurity retrosynthesis and literature benchmarking

## Evaluation framework

| Evaluation stage | Classification | Regression |
|---|---|---|
| Hypothesis generation | Valid | 8/10 |
| Workflow planning | Correct | 8/10 |
| Workflow execution | Successful | 7/10 |
| Outcome | Rejected | 3/10 |

Classification semantics: hypothesis 1=Valid, workflow_planning 1=Correct, workflow_execution 1=Successful, outcome 1=Accepted (task's stated objective meaningfully achieved). Regression is a 0–10 quality score, not a correctness flag. Integer classifications in evaluation.json must match these words.

## What the run accomplished

- Screened 19 A/M model paths (59 reaction nodes): impurity A 12 routes/38 nodes, impurity M 7 routes/21 nodes; all target roots matched provisional acceptability (screening_summary.json, screening_routes.csv).
- Recovered parent racemic-ibuprofen results from historical records: 7 routes and 25 step comparisons, with primary-source mapping to US3385886A Example 4, EP0337803A1 and US5166418A (racemic_ibuprofen_recovered.json, racemic_ibuprofen_comparison.md).
- Produced evidence-tiered comparison and gaps/improvement plan (comparison_report.md, achievements_and_comparison.md, gaps_and_improvement_plan.md).
- Produced a derived case_studies.json and full documentation including the historical recovery protocol.
- Recorded all 19 A/M paths, provisional roots and recovered parent metrics without claiming improved experimental performance.

## What was not accomplished

- No measured isolated yield, purity, INR cost, waste or scale-up improvement was achieved; all metrics null.
- No exact-substrate literature match: CN108794319B / WO2003043625A1 are class/topology overlaps; only 1 analogous and 1 indirect-multi-operation analogy across the 25 parent step comparisons.
- Impurity A and M routes lack citations/procedures in every node (0 traceable, 0 procedure fields); parent comparison has no exact step matches.
- No credible lead/backup identification; osimertinib proposal was held for identity reconciliation and is not the racemic task.

## Regression scores rationale

- **Hypothesis generation (8/10):** The impurity-retrosynthesis question was framed as a comparative evidence audit; A/M and racemic parent targets were distinguished explicitly.
- **Workflow planning (8/10):** Artifact-backed A/M summaries plus recovered parent routes and a prioritized gaps plan were structured around the stated 100 g / >=95% purity question.
- **Workflow execution (7/10):** Both A/M artifacts and the recovered parent comparison were produced with explicit provenance and null metrics; no raw account exports were redistributed.
- **Outcome (3/10):** No measured superiority; no exact-target literature match; root-only matches with class-level overlap; the osimertinib proposal was held for identity reconciliation.

## Evidence boundary

This run is a documentary synthesis of existing sanitized artifacts (existing README.md, comparison_report.md, achievements, gaps, task_record.json and benchmarks/task-002-impurity-retrosynthesis/achieved_metrics.json). No new model job, wet-lab experiment, or exact-pair literature yield was run or consulted. All model-predicted yields, scores and design candidates are predictions, not measurements. Experimental comparison metrics remain null in the source files and are not filled in here. The titles and classifications reflect what the original artifacts explicitly support.

---

Links: [../README.md](../README.md) · [../evolution/README.md](../evolution/README.md) · [../../README.md](../../README.md)
