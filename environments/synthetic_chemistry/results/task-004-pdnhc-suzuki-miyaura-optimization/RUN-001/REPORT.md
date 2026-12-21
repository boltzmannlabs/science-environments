# RUN-001 — Pd-NHC Suzuki-Miyaura blind optimization

## Evaluation framework

| Evaluation stage | Classification | Regression |
|---|---|---|
| Hypothesis generation | Valid | 7/10 |
| Workflow planning | Correct | 7/10 |
| Workflow execution | Successful | 7/10 |
| Outcome | Rejected | 4/10 |

Classification semantics: hypothesis 1=Valid, workflow_planning 1=Correct, workflow_execution 1=Successful, outcome 1=Accepted (task's stated objective meaningfully achieved). Regression is a 0–10 quality score, not a correctness flag. Integer classifications in evaluation.json must match these words.

## What the run accomplished

- Forward prediction top-1 exactly matched the structural target (model score 1.0, feasibility 0.9934); all 30 candidates returned (prediction_summary.json, achievements_and_comparison.md).
- Recovered 5 routes (3 Suzuki, 2 Negishi) with side-product classes (over-reaction, homocoupling, protodehalogenation, demethylation).
- Recommended 10 internal conditions (native yield 32.338% for 8/10; 47.447% nominal highest rejected for low feasibility 0.20), selected high-temperature water/dioxane condition.
- Generated 8 named Pd-NHC design candidates from the local optimizer (heuristic scores 0.55/0.75) and 144 loading-aware candidates (8 recommended, loadings 0.5/2/5 mol%); persistent campaign created with 6 reserved experiments, 0 measurements.
- Produced comparison report, achievements, gaps, run log, validation receipt and comprehensive summary.

## What was not accomplished

- Exact supplied reactant pair absent from top-5 retrosynthesis routes (only R2 partially compatible); route scores were placeholders.
- Condition tool failed 3 of 4 calls (HTTP 429); base/catalyst identity was generic ("palladium catalyst"/"base"); loading was not encoded in the yield model.
- Loading-aware frozen yields identical across loadings for same catalyst/base (8.105–8.886%); yield retention not computable; Parrot predictions not adopted (no Pd).
- No experimental validation: campaign has 0 reviewed measurements, Bayesian fit never performed; all experimental comparison metrics null.

## Regression scores rationale

- **Hypothesis generation (7/10):** Blind optimization framed as top-1 product + Pd-NHC design; blind boundary was preserved (withheld yields not accessed).
- **Workflow planning (7/10):** Six-stage workflow (validate -> predict -> recommend -> constrain -> optimize -> audit) was structured explicitly; blind mode recorded.
- **Workflow execution (7/10):** Forward top-1 exact match, routes, conditions, Pd-NHC and loading-aware candidates, campaign created — all preserved with null experimental metrics.
- **Outcome (4/10):** Product/routes/side-products met general expectations, but the exact supplied pair was absent from top-5, yields are generic, loading retention is unestablished, and 0 measurements exist.

## Evidence boundary

This run is a documentary synthesis of existing sanitized artifacts (existing README.md, comparison_report.md, achievements, gaps, task_record.json and benchmarks/task-004-pdnhc-suzuki-miyaura-optimization/achieved_metrics.json). No new model job, wet-lab experiment, or exact-pair literature yield was run or consulted. All model-predicted yields, scores and design candidates are predictions, not measurements. Experimental comparison metrics remain null in the source files and are not filled in here. The titles and classifications reflect what the original artifacts explicitly support.

---

Links: [../README.md](../README.md) · [../evolution/README.md](../evolution/README.md) · [../../README.md](../../README.md)
