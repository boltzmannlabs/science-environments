# RUN-001 — Fluorinated quinoline retrosynthesis and evidence audit

## Evaluation framework

| Evaluation stage | Classification | Regression |
|---|---|---|
| Hypothesis generation | Valid | 8/10 |
| Workflow planning | Correct | 8/10 |
| Workflow execution | Successful | 7/10 |
| Outcome | Rejected | 4/10 |

Classification semantics: hypothesis 1=Valid, workflow_planning 1=Correct, workflow_execution 1=Successful, outcome 1=Accepted (task's stated objective meaningfully achieved). Regression is a 0–10 quality score, not a correctness flag. Integer classifications in evaluation.json must match these words.

## What the run accomplished

- Preserved all 16 model route proposals (56 reaction-node occurrences) with reactants/intermediates/products and model step yields (route_summary.json).
- Reviewed the top0 selected route with a three-step forward-prediction audit: 2 of 3 checked steps ranked the expected product first (66.67% within-top0 agreement), with atom-map confidence and scientific failure flags (top0_validation.json).
- Produced a per-route numerical yield comparison (route_yield_comparison.csv) and literature comparison tables (achievements_and_comparison.md, comparison_report.md).
- Delivered a comprehensive structure-based DOCX report (retro_benchmark_report.docx) covering all 16 routes and 56 depicted transformations.
- Recorded all 16 route proposals, source target SMILES and explicit transformation counts without asserting chemistry succeeds merely because it maps.

## What was not accomplished

- No experimental target synthesis, measured yield, selectivity or purity was performed; all yields are model fields.
- The selected route's central aryl-ether step lacks a suitable coupling catalyst in the suggested conditions; fluoride-based protection/deprotection is internally inconsistent with TBS retention.
- No exact-target literature route was established; 5 references are catalog context with unmatched substrates; the 32% literature yield (different substrate) is not transferable.
- No 100 g / >=95% purity / INR cost claim; no matched literature superiority demonstrated.

## Regression scores rationale

- **Hypothesis generation (8/10):** Route generation was framed as a candidate-vs-literature comparison; the hypothesis that model-generated routes can be audited for chemical support was sound and the audit identified concrete failure modes.
- **Workflow planning (8/10):** The three-phase workflow (route generation, top0 validation, literature comparison) was structured around what the target needed; the exact target SMILES and 16 route IDs were preserved.
- **Workflow execution (7/10):** All 16 routes generated, top0 three-step audit performed, comparison tables and DOCX written — honest reporting, though the selected route is chemically unsupported.
- **Outcome (4/10):** No improved synthesis was demonstrated; the selected route has unsupported central conditions and fluoride-based protecting-group incompatibility; 0 exact literature routes established.

## Evidence boundary

This run is a documentary synthesis of existing sanitized artifacts (existing README.md, comparison_report.md, achievements, gaps, task_record.json and benchmarks/task-001-fluorinated-quinoline-retrosynthesis/achieved_metrics.json). No new model job, wet-lab experiment, or exact-pair literature yield was run or consulted. All model-predicted yields, scores and design candidates are predictions, not measurements. Experimental comparison metrics remain null in the source files and are not filled in here. The titles and classifications reflect what the original artifacts explicitly support.

---

Links: [../README.md](../README.md) · [../evolution/README.md](../evolution/README.md) · [../../README.md](../../README.md)
