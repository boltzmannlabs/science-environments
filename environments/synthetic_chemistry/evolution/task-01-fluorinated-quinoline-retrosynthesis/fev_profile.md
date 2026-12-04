# Task 01 — FEV profile (chemistry-adapted)

Framework caveat: the FEV paper's exact F1–F6 / E1–E6 category texts could not be downloaded (tokenized Silverchair link timed out; OUP PDF behind Cloudflare). The categories below are adapted to chemistry from the framework structure (Planning–Coordination–Execution–Trace–Repair–Verification; Evidence: claims, sources, interpretation, limitations, provenance, traceability). Do not over-claim precision.

## Functionality profile (F1–F6, chemistry-adapted)

| Axis | Status | Evidence |
|---|---|---|
| F1 Planning | **PARTIAL** | 16 routes + step-tree reconstruction performed, but raw `num_steps` unreliable (16 routes: reported 20/17/3/7/7/3/2/4/15/9/15/32/8/45/3/4) and the derived-vs-reported disagreement is explicitly documented. No planning objective is recorded beyond "generate routes" |
| F2 Coordination | **LIMITED** | Tools run in one session (retrosynthesis, forward prediction, atom mapping, impurity, condition recommendation). No multi-agent/multi-tool coordination record |
| F3 Execution | **DEMONSTRATED** | Routes generated and saved; 3 top0 steps reviewed with saved tool outputs. No wet-lab execution |
| F4 Trace capture | **PARTIAL** | Saved JSON (route_summary.json, top0_validation.json) captures steps, scores, confidences and condition suggestions. Original raw exports intentionally omitted — no job IDs in public package |
| F5 Repair | **PARTIAL / documentary** | Discrepancies named (num_steps vs tree steps; 3 condition/forward contradictions), but not auto-repaired; repairs are documentary, not executed |
| F6 Verification | **PARTIAL** | 2/3 reviewed steps have expected product ranked first (descriptive). No independent chemical confirmation. Tests 16/20 pass after verification (4 pre-existing local-link failures). RDKit verification performed in this review |

## Evidence profile (E1–E6, chemistry-adapted)

| Axis | Status | Evidence |
|---|---|---|
| E1 Traceability | **PARTIAL** | Saved route_summary.json, top0_validation.json, achieved_metrics.json link to tasks/benchmarks/results folders. No backend job IDs (intentionally excluded) |
| E2 Traceable claims | **PARTIAL** | Claims are linked to saved JSON but literature matches are explicitly incomplete (5 references, 0 exact-target routes) |
| E3 Context | **PARTIAL** | Literature catalogs cite reaction-family precedents (protection, diaryl ether) with substrate-mismatch caveats. No exact-substrate literature established |
| E4 Interpretation | **PARTIAL** | Predicted yields, model confidences and "illustrative products" are distinguished from measurements; literature yields for different substrates are labelled as such |
| E5 Limitations | **PARTIAL** | Explicit limitations: no experiment, no exact-target literature, no measured yield/selectivity, no conditions validated |
| E6 Provenance | **PARTIAL** | Routing/target known; 16-route and 3-step records preserved. Original backend jobs and raw service outputs omitted by design |

## Validation level assignment

- **V0 (illustrative output)** — required baseline. Met: outputs are model-only illustrations.
- **V1 (demonstrated execution)** — tool jobs were submitted and returned outputs in the originating session. **Met (documented)**. This is the highest level supported by the saved artifacts alone.
- **V2 (replayable computation)** — RDKit re-parses, tests run, route_summary arithmetic re-verified in this review. All recorded artifacts can be re-checked by tests and by the comparison scripts. **Met (replayable computation, documented)**.
- **V3 (scientifically evaluated computation)** — requires matched, comparable metrics against an independent reference. No exact-target literature match; no measured yield; no literature-error calculation. **Not met**. Accuracy (structural match) alone is explicitly insufficient.
- **V4 (prospective empirical evaluation)** — requires new experiments vs reference conditions. None performed. **Not met**.

**Final validation level: V2 (replayable computation).**

Prerequisites: V1 met → V2 met. V3 not met (no matched reference). V4 not met.

Qualifier: FEV profile separate from accuracy; no combined score invented. Same for FEV and ChemEval2 metrics.
