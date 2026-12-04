# Task 06 — FEV profile (chemistry-adapted)

Framework caveat: exact F1–F6 / E1–E6 category texts could not be downloaded. Adaptation from framework structure.

## Functionality profile (F1–F6, chemistry-adapted)

| Axis | Status | Evidence |
|---|---|---|
| F1 Planning | **DEMONSTRATED** | Multi-stage blind protocol: structure validation, 55 routes, forward, condition tool (failed 1st, succeeded 2nd), impurity prediction, 480-candidate campaign, 13-prediction yield model, curated-recipe search |
| F2 Coordination | **DEMONSTRATED** | Multi-tool: RDKit + Boltzmann platform (retrosynthesis, forward, condition_recommendation, impurity_prediction) + local BayBE v1 campaign |
| F3 Execution | **PARTIAL** | 9 stages executed (run_log.md); 9 of 14 objectives reached. Condition tool failed twice (HTTP 429), retried once. No wet-lab execution |
| F4 Trace capture | **DEMONSTRATED** | run_log.md (9 ordered entries), structure_validation.json (17 structures), forward_predictions.json, condition_candidates.json (first attempt + retry), impurity_candidates.json, optimizer_campaigns.json, condition_recommendations.csv |
| F5 Repair | **PARTIAL** | First condition attempt failed (429 + 300 s timeout); retried once and succeeded. Failed-then-succeeded documented; no further auto-repair |
| F6 Verification | **PARTIAL** | RDKit structure validation; forward top-1 = target; solvent-blind diagnostic verified (≤0.117 pp within-pair vs 39.73 pp across catalysts); 480 candidates compiled and 12-run diverse batch selected |

## Evidence profile (E1–E6, chemistry-adapted)

| Axis | Status | Evidence |
|---|---|---|
| E1 Traceability | **DEMONSTRATED** | run_log.md, condition_candidates.json, optimizer_campaigns.json, condition_recommendations.csv, summary.md all link |
| E2 Traceable claims | **PARTIAL** | Claims separated by integrity: blind literature inputs never fed; yield model explicitly labelled solvent-blind; ICH classification statement qualified as "stated, not retrieved" |
| E3 Context | **PARTIAL** | Literature (Salami et al. 2025, DOI 10.1002/open.202500138) used only post-hoc; literature values not fed into predictions |
| E4 Interpretation | **PARTIAL** | Scenarios vs matched rows correctly separated (0 matched rows); conclusions explicitly labelled NOT EVALUABLE |
| E5 Limitations | **PARTIAL** | No solvent ranking; no MAE; no green-vs-conventional; blinding compromised; yields never used as inputs |
| E6 Provenance | **DEMONSTRATED** | Job IDs in run_log.md; campaign IDs in optimizer_campaigns.json; integrity block explicit (no lab experiments; training-data provenance unknown) |

## Validation level assignment

- **V0** Met. **V1** Met (compute runs). **V2** Met (RDKit, all JSON/CSV re-parsed in this review; 2 test failures pre-existing due to missing `comprehensive_summary.md` — separate from FEV validation). **V3** Not met (no matched literature; no yield MAE). **V4** Not met.

**Final validation level: V2.** Note: V2 not V3 — V3 is not awarded from accuracy alone; literature comparison is documentary only.
