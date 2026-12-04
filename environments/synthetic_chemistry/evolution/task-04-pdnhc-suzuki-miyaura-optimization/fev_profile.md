# Task 04 — FEV profile (chemistry-adapted)

Framework caveat: exact F1–F6 / E1–E6 category texts could not be downloaded from the FEV paper. Adaptation is from the framework structure; do not over-claim precision.

## Functionality profile (F1–F6, chemistry-adapted)

| Axis | Status | Evidence |
|---|---|---|
| F1 Planning | **DEMONSTRATED** | Multi-stage blind optimization protocol: input validation, retrosynthesis, forward, conditions, Pd-NHC constraint, loading-aware design, campaign. 8 stages across 14–15 recorded jobs |
| F2 Coordination | **DEMONSTRATED** | Multi-tool: RDKit + Boltzmann platform (retrosynthesis, forward_reaction, impurity_prediction, condition_recommendation) + Parrot + local reaction-optimizer (BayBE v1). Logging and retries (HTTP 429 → retry) documented |
| F3 Execution | **PARTIAL** | Computational stages executed (product prediction, routes, conditions, design, campaign reservation). No wet-lab execution. Condition-recommendation 4/14 calls succeeded |
| F4 Trace capture | **DEMONSTRATED** | 15-entry run_log.md, prediction_summary.json (structured, validated fields), task_record.json with source job IDs. Raw service exports excluded by design (by task scope) |
| F5 Repair | **PARTIAL** | Retry after 3× HTTP 429 → bounded retry succeeded; reversed-order condition_recommendation run flagged chemically invalid (catalyst-free yields 22–77%) and discarded. Parrot top-1 not adopted (chemically implausible) |
| F6 Verification | **PARTIAL** | RDKit validation of all three input structures; RDKit canonical match of top-1 product to target; routes R1–R5 all parse; side-product candidates all parse |

## Evidence profile (E1–E6, chemistry-adapted)

| Axis | Status | Evidence |
|---|---|---|
| E1 Traceability | **DEMONSTRATED** | Run log with 15 ordered entries and call IDs (truncated in artifacts as intended). task_record.json and prediction_summary.json preserve the full record |
| E2 Traceable claims | **PARTIAL** | Claims explicitly separated from design hypotheses (e.g. loading model scores 0.55/0.75 as design scores, not yields); experimental comparison explicitly absent |
| E3 Context | **PARTIAL** | 5 literature-referenced catalyst families (Pd-PEPPSI-IPr/IPent, trans-[Pd(NHC)Cl2(DMS)], [Pd(NHC)Cl(1-tBu-indenyl)], [Pd(NHC)(mu-Cl)Cl]2, Pd(NHC)(allyl)Cl) — literature-class only, 0 exact precedents |
| E4 Interpretation | **PARTIAL** | Scores (native yield 32.338%, feasibility 0.78, composite 0.48, design priors, frozen yield estimates 8.105–8.886%) all tagged as model outputs. Yield is loading-blind: no loading retention can be computed |
| E5 Limitations | **PARTIAL** | No measured yield; no matched literature; design is not optimization; loading is blind; not validated experimentally |
| E6 Provenance | **DEMONSTRATED** | Source job IDs, Parrot config, local pipeline provenance preserved. Raw service exports excluded by task-scope decision |

## Validation level assignment

- **V0** Met. **V1** Met (computational stages executed, outputs saved; no wet lab). **V2** Met (RDKit re-parse, run_log.md, task_record.json, predictions re-verified in this review). **V3** Not met (no matched literature metrics; no measured yield; no yield error MAE). **V4** Not met.

**Final validation level: V2.** Quality qualifier: V2 reaches 0 errors in structure/audit, but 0 validated design outcomes. Loading-aware yield is loading-blind by construction.
