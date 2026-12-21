# Results index by task

| Task | What was obtained | Output files |
|---|---|---|
| [task-001-fluorinated-quinoline-retrosynthesis](task-001-fluorinated-quinoline-retrosynthesis/README.md) | 16 computational route proposals, selected-route audit, literature comparisons and explicit failure flags | JSON, CSV, comparison Markdown and structure-based DOCX |

Every output for Task 01 is under `task-001-fluorinated-quinoline-retrosynthesis/`. Future tasks should use their own matching folder, keeping datasets and experimental/computational evidence separate. No observed target yield or experimentally improved route was produced.

## Task 02 — Impurity retrosynthesis

[Complete task](../tasks/task-002-impurity-retrosynthesis/README.md) · [Literature and achieved metrics](../benchmarks/task-002-impurity-retrosynthesis/README.md) · [Outputs and improvement gaps](../results/task-002-impurity-retrosynthesis/README.md). A/M: 19 paths and 59 reaction nodes screened; the separately recovered racemic parent run has 7 paths and 25 node comparisons. No experimental literature superiority is claimed.

## Task 03 — Indole forward prediction

[Saved results and candidate files](task-003-indole-forward-prediction/README.md) · [Task](../tasks/task-003-indole-forward-prediction/README.md) · [Literature benchmark](../benchmarks/task-003-indole-forward-prediction/README.md).

## Task 04 — Pd-NHC Suzuki–Miyaura blind optimization

[Outputs and comparisons](task-004-pdnhc-suzuki-miyaura-optimization/README.md) · [Task](../tasks/task-004-pdnhc-suzuki-miyaura-optimization/README.md) · [Benchmark](../benchmarks/task-004-pdnhc-suzuki-miyaura-optimization/README.md). Model predictions and design hypotheses only; no experimental validation.

## Task 05 — microwave catalytic amidation

[Outputs and comparisons](task-005-microwave-catalytic-amidation/README.md) · [Task](../tasks/task-005-microwave-catalytic-amidation/README.md) · [Benchmark](../benchmarks/task-005-microwave-catalytic-amidation/README.md). Condition audit, literature comparison and catalytic design campaigns; no measured yields or experimental superiority.

## Task 06 — Green-solvent Suzuki–Miyaura optimization

[Outputs and comparisons](task-006-green-solvent-suzuki-optimization/README.md) · [Task](../tasks/task-006-green-solvent-suzuki-optimization/README.md) · [Benchmark](../benchmarks/task-006-green-solvent-suzuki-optimization/README.md). Blind solvent comparison against a verified 2025 ChemistryOpen paper; condition-aware design with a solvent-blind yield model; no experimental validation.


---

## Evolution — consolidated comparison (all synthetic_chemistry tasks)

**Scope:** Review of all existing runs in `environments/synthetic_chemistry/results/`
**Workflow:** Four-stage view — Hypothesis Generation → Workflow Design → Workflow Execution → Results
**Date:** 2026-12-04

**Blind-boundary rule:** no withheld benchmark yields, experimental optima, or exact-pair literature
records were accessed during this review. All numbers are model outputs, design hypotheses, or
documentary literature values; none is a laboratory result. No original tasks were rerun.

## Consolidated comparison table

| Task | Hypothesis / objective | Workflow steps & tools | Execution status | Results & metrics | Improvements | Gaps / failures | Pending actions |
|---|---|---|---|---|---|---|---|
| task-001-fluorinated-quinoline-retrosynthesis | Find synthetic routes to fluorinated quinoline ether; audit selected route; compare with literature | 16 routes via Boltzmann `retrosynthesis`; top0 stepwise audit via `forward_reaction` / `atom_mapping` / `impurity_prediction` / `condition_recommendation`; RDKit; DOCX; Python tests | Completed historically; no re-run | 16 routes, 56 nodes; top0 2/3 forward match (66.67%); illustrative top1 product 39.15%; 0 measured yields | Explicit step counts separated from unreliable `num_steps`; numerical comparison tables; sanitized DOCX | Central aryl ether ranked last / score 0; TBAF opposes TBS retention; no exact-substrate literature match (32% ref is different compound) | Structure-indexed literature search; precursor-identity check; prospective experimental validation |
| task-002-impurity-retrosynthesis | Screen A/M impurities and parent racemate vs literature; recommend lead or state hold | `retrosynthesis` (historical); RDKit root checks; documentary literature comparison; sanitized derivative recovery | Completed historically; parent run recovered | 19 A/M paths / 59 nodes (12/7); 19/19 root matches; parent 7 routes/25 steps; 0 citations/procedures; 0 exact matches in inspected sources | Recovery of separate parent run; evidence-tier isolation | No conditions, citations, procedures in nodes; no validated lead; osimertinib identity unresolved; patent yields not transferable | Resolve structure/stereo/form; exact-substrate matched review; safety review; authorized controlled comparison |
| task-003-indole-forward-prediction | Predict major products for ten indole amide substrates; evaluate post hoc | 10 blind `forward_reaction` calls (substrate-only); RDKit canonical match; Morgan Tanimoto; SI PDF extraction | Completed historically; no rerun after disclosure | 0/10 exact matches; nearest similarity 0.4062–0.5333; 297 transcribed candidates; SI yields: 65–96% | SI extraction substantiated reactant/product associations; transcription of all candidates; structured gap analysis | Solvent/TFA/light not encoded; 0/10 top-1 correct; 1a/1f/1j top-1 = starting material; 1d agent selection fabricated | Reconcile transcribed candidates with original outputs; condition-aware separate experiment; prospective holdout |
| task-004-pdnhc-suzuki-miyaura-optimization | Blind Pd-NHC Suzuki–Miyaura multi-tool evaluation | `retrosynthesis` (5 routes); `forward_reaction` (30 candidates); `impurity_prediction` (9 retained); `condition_recommendation` (3 failures + 1 success); Parrot external (15); local `reaction-optimize` + frozen yield; `campaign_cli` | Completed historically; 3/4 condition calls failed (HTTP 429) | Top-1 exact match (1.0); 5 routes (3 Suzuki + 2 Negishi, exact pair absent); 10 conditions (32.338% yield); 8 Pd-NHC candidates; 9 loading-aware yields (8.105–8.886%); 0 measurements | Correct product connectivity recovered; order-sensitivity probe rejected invalid high-yield records; freeze-before-compare discipline | Exact pair not in top-5; yields non-discriminating; frozen ReactionT5 ignores loading; Parrot lacks Pd; no Bayesian fit | Execute HTE reservation; reduced-loading retention study; loading-aware yield model; non-blind benchmark validation |
| task-005-microwave-catalytic-amidation | Blind microwave catalytic amidation (hindered pair) | 1 `condition_recommendation` job; `reaction-optimize` BayBE v1 (192 candidates); `campaign_cli` (4 reserved); prior-yield seeding; literature verification | Completed historically; 1 internal job; no measurements | 10 conditions all with `catalyst_name: []`; 53.52–60.67% yield (5 values repeated across 10 rows); 5 literature sources verified; 0 Bayesian fits; NOT_EVALUABLE | Catalyst-constraint detection; prior-yield contamination prevented (explicitly excluded from FIT, QC flags); catalytic coverage restored via optimizer | Core objective not met (no catalyst-bearing condition); no microwave time; designated 2025 HTE paper unidentified; yields non-discriminating | Obtain HTE paper; supply real substrate matrix; catalytic microwave-aware condition recommendation; ≥4 reviewed measurements |
| task-006-green-solvent-suzuki-optimization | Blind green-vs-conventional solvent comparison | `retrosynthesis` (55 routes); `forward_reaction` (exact match); `condition_recommendation` (failed + distinct retry); `impurity_prediction` (12 candidates); local `reaction-optimize` (480 candidates, 12-run batch); E-factor scenario | Completed historically; 1 condition failure then retry | 17/17 valid; 55 routes, exact top-1 (score 0.99999998); 10 dioxane/water conditions; 13 solvent-blind yields (≤0.117 pp within-pair); E-factor 22.54→3.29 (scenario); ~43% completion | Structure and reaction recovery (strongest); catalyst/base aligned with Table 2; quantified solvent blindness | No solvent ranking; no DES top-3; no MAE; no green-vs-conventional claim; blinding compromised; ICH exclusion unresolved; E-factor scenario only | Condition-aware yield model; preregistered 12-run batch with reviewed measurements; ICH Q3C(R9) classifications; mass-balance / measured E-factor |

## Stage-completion matrix

| Task | Hypothesis | Design | Execution | Results |
|---|---|---|---|---|
| task-01 | ✓ Complete | ✓ Complete | ✓ Complete (historical) | ✓ Complete (computational) |
| task-02 | ✓ Complete | ✓ Complete | ✓ Complete (historical + recovered) | ✓ Complete (computational) |
| task-03 | ✓ Complete | ✓ Complete | ✓ Complete (historical) | ✓ Complete (computational; 0 exact matches) |
| task-04 | ✓ Complete | ✓ Complete | ✓ Complete (historical; 3 failures) | ✓ Complete (computational; partial overall) |
| task-05 | ✓ Complete | ✓ Complete | ✓ Complete (historical) | ✓ Complete (computational; NOT_EVALUABLE) |
| task-06 | ✓ Complete | ✓ Complete | ✓ Complete (historical; 1 retry) | ✓ Complete (computational; NOT_EVALUABLE) |

## Stage-by-stage evaluation

### Hypothesis Generation

All six tasks framed a falsifiable hypothesis at the start and kept it frozen:

- **Task 01** — generated routes → audit selected route → compare with literature.
- **Task 02** — screen A/M and parent racemate → recommend lead or state hold.
- **Task 03** — blind forward prediction → evaluate post hoc.
- **Task 04** — blind Pd-NHC optimization → distill best condition + loading trade-off.
- **Task 05** — blind catalytic microwave amidation → rank conditions, rank solvents.
- **Task 06** — blind green solvent comparison → rank solvents, select protocol.

**Assessment:** all stage-1 hypotheses are explicit, frozen and testable. However, none of the six tasks
published a formal preregistered objective or a prespecified improvement criterion before measurement —
the criteria were written *after* freezing, during packaging, and most remain aspirational.

### Workflow Design

Every task designed a multi-stage pipeline with tool assignments, inputs and constraints:

- **Tasks 04–06** show the most detailed workflow design (explicit condition spaces, campaign tooling,
  loading encoding, blind flags).
- **Task 01** designed 3 phases; **Task 02** 6 phases; **Task 03** ~4 steps.
- Common design choices: RDKit validation, vintage platform tooling (`retrosynthesis`, `forward_reaction`,
  `condition_recommendation`, `impurity_prediction`), local optimization (BayBE v1), local campaign tracking.

**Assessment:** design is complete but uneven — Tasks 04–06 are well-specified; Task 02's lead-recommendation
phase is stalled on missing inputs (no supplier INR quotes, no measured yields); Task 03 has no
condition-encoding capability by design (substrate-only).

### Workflow Execution

- **Tasks 01, 02, 03:** all jobs completed historically during the originating session; no live re-run was
  performed during packaging (0 model jobs, 0 wet-lab experiments).
- **Task 04:** 3 of 4 internal condition calls failed with HTTP 429; a bounded retry succeeded. Parrot
  executed; Reaxys license-gated (not available).
- **Task 05:** 1 condition job completed cleanly.
- **Task 06:** 1 condition job failed (429 + timeout); a distinct retry succeeded.
- Common failure modes: transient HTTP 429 rate limiting, license-gated tools (Reaxys), and unsupported
  `condition_recommendation` outputs that cannot encode conditions.

**Assessment:** execution is complete (historical) but is *not* a fresh execution. Only Tasks 04–06 include
local optimizer runs, campaign creation and prior-yield seeding. No Bayesian fit occurred anywhere.

### Results

| Metric family | Tasks 01/02/03/04/05/06 |
|---|---|
| Product prediction | T01: top0 expected products 2/3 (66.67%); T03: 0/10 exact; T04: 1/1; T06: 1/1 (score 0.99999998) |
| Route recovery | T01: 16 routes; T02: 19 A/M + 7 parent; T04: 5 (exact pair absent); T06: 55 routes |
| Conditions | T04: 10 conditions, 32.338% yield; T05: 10 conditions, all catalyst-empty; T06: 10 diode conditions |
| Side products | T04: 9 retained; T06: 12 condition-blind; T05: none |
| Design campaigns | T04: 8 Pd-NHC, 9 yields; T05: 192 candidates, 0 measurements; T06: 480 candidates, 12-run batch |
| Measured yields | **None** in any task |
| Campaign fits | **None** in any task |

**Assessment:** structure and reaction recovery are the strongest results (T04 product match, T06 exact match,
T05/T06 optimizer compilations). The decisive gap in all six is the absence of reviewed measurements —
no Bayesian fit, no MAE, no loading-retention claim, no matched literature comparison.

## Completed, partially completed, and missing stages

**Completed:** all six tasks completed hypothesis generation, workflow design and (historical) execution;
results are computed and documented for all six.

**Partially completed:**

- Task 01 — central ether step unresolved; no exact-substrate literature match.
- Task 02 — no lead validated; osimertinib identity unresolved.
- Task 03 — 0/10 exact matches; no condition-aware assessment.
- Task 04 — exact pair not in top-5 routes; loading not validated; 0 measurements.
- Task 05 — catalyst constraint failed; no microwave time; no measurements; paper unidentified.
- Task 06 — no solvent ranking; blinding compromised; ICH unresolved; E-factor scenario only.

**Missing (never completed):**

- Measured yield / purity / INR superiority — **all six tasks**.
- Experimental validation — **all six tasks**.
- Fresh (non-historical) execution — **all six tasks**.
- Bayesian fit / reviewed measurements — **all six tasks**.
- Condition-aware yield models that encode solvent/temperature/time — **all six tasks**.

---

## RUN-001 — per-task evaluation reports

Each task has a `RUN-001/` subfolder with `REPORT.md` (four-stage evaluation), `provenance.json` and `evaluation.json`, plus `artifacts/` (file copies). Each task has a per-stage four-stage mapping in `evolution/README.md` (Hypothesis Generation → Workflow Design → Workflow Execution → Results) and a consolidated comparison above.
