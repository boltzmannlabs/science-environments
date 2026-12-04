# Task 01 — Results

**Phase status:** **Completed (computational); scientific conclusion: not validated**

## Results at a glance

| Metric | Value |
|---|---|
| Routes generated | 16 |
| Reaction-node occurrences across routes | 56 |
| Routes with separate stepwise checks | 1 (top0) |
| Steps with separate stepwise checks | 3 |
| top0 expected product ranked first | 2/3 = 66.67% |
| Exact-target experimental preparations | 0 |
| Exact-target literature routes established | 0 |
| Measured target yield/selectivity | not available (null) |
| Literature yield for different substrate | 32% (TBS deprotection, different compound) |
| Best illustrative model product | top1 = 39.15% (illustrative, not observed) |
| top0 illustrative model product | 30.91% (illustrative, not observed) |

## Step-wise top0 review

| Step | Forward score | Mapping confidence | Condition-tool yield | Condition-tool reagents | Verdict |
|---|---|---|---|---|---|
| 1 TBS protection | 0.999999812 | 0.27964 | 81.26% | TBAF/THF 20–30 °C | Reject — fluoride opposes TBS retention |
| 2 Aryl ether formation | 0 (rank last) | 0.21971 | 77.94% | pyridine/THF, no coupling catalyst | Unresolved central coupling |
| 3 Deprotection | 0.999999837 | 0.66765 | 62.02% | TBAF/THF 20–30 °C | Plausible class analogy only |

## Achievements

- 16 routes preserved with precursor/product SMILES, model rankings and explicit step counts.
- top0 audit exposed 2 of 3 internal inconsistencies (central ether step rank-last / score 0;
  TBAF incompatible with TBS protection).
- Literature comparison tables and paper catalog with 5 references.

## Gaps and failures

- Central aryl ether formation is unsupported: expected product ranked last, score 0, no
  coupling catalyst.
- Protection/deprotection conditions both use fluoride — inconsistent with retaining TBS.
- No same-substrate literature precedent; 32% reference is a different compound.
- No calibrated model provenance; reported `num_steps` (20 for top0) disagrees with explicit
  tree steps (3).

## Improvements achieved

- Separation of explicit transformation counts from unreliable `num_steps`.
- Distinction of predicted vs observed yields in all tables.
- Sanitized DOCX report + executable data-consistency tests.

## Pending actions

1. Structure-indexed literature search for the exact target.
2. Independent check of precursor identity and condition compatibility.
3. Qualified prospective experimental evaluation (if authorized).

## Stage completion summary

| Stage | Status |
|---|---|
| Hypothesis generation | Completed |
| Workflow design | Completed |
| Workflow execution | Completed (historical) |
| Results | Completed (computational); no experimental validation |
