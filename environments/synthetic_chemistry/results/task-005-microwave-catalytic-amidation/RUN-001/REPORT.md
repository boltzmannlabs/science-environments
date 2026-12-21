# RUN-001 — Microwave-assisted catalytic amidation blind study

## Evaluation framework

| Evaluation stage | Classification | Regression |
|---|---|---|
| Hypothesis generation | Valid | 6/10 |
| Workflow planning | Correct | 7/10 |
| Workflow execution | Unsuccessful | 4/10 |
| Outcome | Rejected | 3/10 |

Classification semantics: hypothesis 1=Valid, workflow_planning 1=Correct, workflow_execution 1=Successful, outcome 1=Accepted (task's stated objective meaningfully achieved). Regression is a 0–10 quality score, not a correctness flag. Integer classifications in evaluation.json must match these words.

## What the run accomplished

- One internal condition_recommendation job (6b05bcdf8b9d410520f9a7b3) was submitted once and polled to terminal completion; 10 conditions returned with native yields 53.52–60.67% (condition_summary.json).
- Constraint audit explicitly flagged that every candidate had empty catalyst_name and no heating mode or time — output fails the catalytic requirement by construction.
- Five contextual literature sources (L1–L5) were retrieved and verified with DOI/PMID/PMC provenance (papers.md).
- Local optimizer compiled 192 catalytic candidates, selected 8 diverse initial designs, reserved 4 experiments in a persistent campaign (zero measurements), seeded 10 prior yields as excluded/QC-flagged priors, and selected 8 untested conditions (optimizer_campaigns.json).
- Produced comparison, achievements, gaps, run log, validation receipt and comprehensive summary with all unavailable metrics explicitly null.

## What was not accomplished

- The required catalytic-microwave constraint was not met: all ten conditions have catalyst_name: [], no heating mode, no time, no side-product prediction.
- Yields were non-discriminating (five repeated values across 10 conditions) and cannot be validated against any measured exact-pair yield (designated 2025 HTE paper not identified).
- No solvent ranking, no steric-class floor, no microwave-time objective, no impurity match; all experimental comparison metrics null.
- Both optimizer campaigns have zero reviewed measurements; no Bayesian fit occurred; no candidate is empirically supported.

## Regression scores rationale

- **Hypothesis generation (6/10):** Blind catalytic amidation was framed as a constraint-checked condition recommendation; the task required catalytic microwave conditions.
- **Workflow planning (7/10):** Condition recommendation + literature verification + local DOE + provenance was structured correctly.
- **Workflow execution (4/10):** The internal condition tool returned a non-compliant output: 10 candidates with empty catalyst_name, no heating mode, no time; earlier calls failed with HTTP 429.
- **Outcome (3/10):** No catalytic/microwave compliance, no design-space measurement, no Bayesian fit, no exact-pair comparison; 0 reviewed measurements.

## Evidence boundary

This run is a documentary synthesis of existing sanitized artifacts (existing README.md, comparison_report.md, achievements, gaps, task_record.json and benchmarks/task-005-microwave-catalytic-amidation/achieved_metrics.json). No new model job, wet-lab experiment, or exact-pair literature yield was run or consulted. All model-predicted yields, scores and design candidates are predictions, not measurements. Experimental comparison metrics remain null in the source files and are not filled in here. The titles and classifications reflect what the original artifacts explicitly support.

---

Links: [../README.md](../README.md) · [../evolution/README.md](../evolution/README.md) · [../../README.md](../../README.md)
